"""JSON to Markdown parser."""

import json
from pathlib import Path
from typing import Any, Dict, List, Optional, Union

from docmark.parsers.base import BaseParser


class JSONParser(BaseParser):
    """Parser for JSON files.
    
    Converts JSON data to readable Markdown with support for:
    - Nested objects and arrays
    - Tables for arrays of objects
    - Code blocks for complex structures
    - Custom formatting options
    """
    
    extensions = (".json", ".jsonc", ".json5")
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """Initialize JSON parser.
        
        Args:
            config: Optional configuration with keys:
                - table_for_arrays: Use tables for arrays of objects (default: True)
                - code_block_complex: Use code blocks for complex structures (default: True)
                - max_table_rows: Maximum rows in table before using code block (default: 50)
                - indent: Indentation for nested structures (default: 2)
        """
        super().__init__(config)
        self.table_for_arrays = self.config.get("table_for_arrays", True)
        self.code_block_complex = self.config.get("code_block_complex", True)
        self.max_table_rows = self.config.get("max_table_rows", 50)
        self.indent = self.config.get("indent", 2)
    
    def parse(self, content: str, source_path: Optional[Path] = None) -> str:
        """Parse JSON content and convert to Markdown.
        
        Args:
            content: Raw JSON content.
            source_path: Optional source file path.
            
        Returns:
            Markdown representation.
        """
        try:
            data = json.loads(content)
        except json.JSONDecodeError as e:
            return f"```json\n{content}\n```\n\n**Error parsing JSON:** {e}"
        
        return self._convert_value(data, 0)
    
    def parse_file(self, file_path: Path) -> str:
        """Parse a JSON file.
        
        Args:
            file_path: Path to JSON file.
            
        Returns:
            Markdown representation.
        """
        content = self._read_file(file_path)
        return self.parse(content, file_path)
    
    def _convert_value(self, value: Any, depth: int) -> str:
        """Convert a JSON value to Markdown.
        
        Args:
            value: JSON value to convert.
            depth: Current nesting depth.
            
        Returns:
            Markdown string.
        """
        if value is None:
            return "*null*"
        elif isinstance(value, bool):
            return f"**{str(value).lower()}**"
        elif isinstance(value, (int, float)):
            return str(value)
        elif isinstance(value, str):
            # Check if it's a multi-line string
            if "\n" in value:
                return f"\n```\n{value}\n```\n"
            return value
        elif isinstance(value, list):
            return self._convert_array(value, depth)
        elif isinstance(value, dict):
            return self._convert_object(value, depth)
        else:
            return str(value)
    
    def _convert_object(self, obj: Dict[str, Any], depth: int) -> str:
        """Convert a JSON object to Markdown.
        
        Args:
            obj: JSON object to convert.
            depth: Current nesting depth.
            
        Returns:
            Markdown string.
        """
        if not obj:
            return "*empty object*"
        
        result = []
        indent = "  " * depth
        
        for key, value in obj.items():
            if isinstance(value, (dict, list)) and self._is_complex(value):
                result.append(f"\n{indent}### {key}\n")
                result.append(self._convert_value(value, depth + 1))
            else:
                converted = self._convert_value(value, depth + 1)
                result.append(f"{indent}- **{key}**: {converted}")
        
        return "\n".join(result) + "\n"
    
    def _convert_array(self, arr: List[Any], depth: int) -> str:
        """Convert a JSON array to Markdown.
        
        Args:
            arr: JSON array to convert.
            depth: Current nesting depth.
            
        Returns:
            Markdown string.
        """
        if not arr:
            return "*empty array*"
        
        # Check if this is an array of objects that can be a table
        if (self.table_for_arrays and 
            all(isinstance(item, dict) for item in arr) and
            len(arr) <= self.max_table_rows):
            return self._convert_array_to_table(arr)
        
        # Use code block for complex arrays
        if self.code_block_complex and self._is_complex(arr):
            return f"\n```json\n{json.dumps(arr, indent=self.indent)}\n```\n"
        
        # Convert to list
        result = []
        indent = "  " * depth
        
        for i, item in enumerate(arr, 1):
            if isinstance(item, (dict, list)):
                result.append(f"\n{indent}{i}. ")
                result.append(self._convert_value(item, depth + 1))
            else:
                converted = self._convert_value(item, depth + 1)
                result.append(f"{indent}- {converted}")
        
        return "\n".join(result) + "\n"
    
    def _convert_array_to_table(self, arr: List[Dict[str, Any]]) -> str:
        """Convert an array of objects to a Markdown table.
        
        Args:
            arr: Array of objects.
            
        Returns:
            Markdown table string.
        """
        if not arr:
            return ""
        
        # Get all unique keys
        all_keys = []
        for item in arr:
            for key in item.keys():
                if key not in all_keys:
                    all_keys.append(key)
        
        # Build table
        result = []
        result.append("\n| " + " | ".join(all_keys) + " |")
        result.append("| " + " | ".join(["---"] * len(all_keys)) + " |")
        
        for item in arr:
            row = []
            for key in all_keys:
                value = item.get(key, "")
                if isinstance(value, (dict, list)):
                    value = json.dumps(value)
                elif value is None:
                    value = ""
                row.append(str(value).replace("|", "\\|"))
            result.append("| " + " | ".join(row) + " |")
        
        return "\n".join(result) + "\n"
    
    def _is_complex(self, value: Any) -> bool:
        """Check if a value is complex enough to need special formatting.
        
        Args:
            value: Value to check.
            
        Returns:
            True if complex, False otherwise.
        """
        if isinstance(value, dict):
            return len(value) > 5 or any(
                isinstance(v, (dict, list)) for v in value.values()
            )
        elif isinstance(value, list):
            return len(value) > 10 or any(
                isinstance(item, (dict, list)) for item in value
            )
        return False
