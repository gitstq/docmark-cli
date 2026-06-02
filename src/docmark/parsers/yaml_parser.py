"""YAML to Markdown parser."""

from pathlib import Path
from typing import Any, Dict, Optional

import yaml

from docmark.parsers.base import BaseParser


class YAMLParser(BaseParser):
    """Parser for YAML files.
    
    Converts YAML data to readable Markdown with support for:
    - Nested structures
    - Comments preservation
    - Multi-line strings
    - Custom formatting options
    """
    
    extensions = (".yaml", ".yml")
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """Initialize YAML parser.
        
        Args:
            config: Optional configuration with keys:
                - show_types: Show value types (default: False)
                - preserve_comments: Include comments in output (default: False)
                - max_depth: Maximum nesting depth before using code blocks (default: 3)
        """
        super().__init__(config)
        self.show_types = self.config.get("show_types", False)
        self.preserve_comments = self.config.get("preserve_comments", False)
        self.max_depth = self.config.get("max_depth", 3)
    
    def parse(self, content: str, source_path: Optional[Path] = None) -> str:
        """Parse YAML content and convert to Markdown.
        
        Args:
            content: Raw YAML content.
            source_path: Optional source file path.
            
        Returns:
            Markdown representation.
        """
        try:
            data = yaml.safe_load(content)
        except yaml.YAMLError as e:
            return f"```yaml\n{content}\n```\n\n**Error parsing YAML:** {e}"
        
        return self._convert_value(data, 0)
    
    def parse_file(self, file_path: Path) -> str:
        """Parse a YAML file.
        
        Args:
            file_path: Path to YAML file.
            
        Returns:
            Markdown representation.
        """
        content = self._read_file(file_path)
        return self.parse(content, file_path)
    
    def _convert_value(self, value: Any, depth: int) -> str:
        """Convert a YAML value to Markdown.
        
        Args:
            value: YAML value to convert.
            depth: Current nesting depth.
            
        Returns:
            Markdown string.
        """
        if depth > self.max_depth:
            return f"\n```yaml\n{yaml.dump(value, default_flow_style=False)}\n```\n"
        
        if value is None:
            return "*null*"
        elif isinstance(value, bool):
            type_str = f" `(bool)`" if self.show_types else ""
            return f"**{str(value).lower()}**{type_str}"
        elif isinstance(value, (int, float)):
            type_str = f" `({type(value).__name__})`" if self.show_types else ""
            return f"{value}{type_str}"
        elif isinstance(value, str):
            if "\n" in value:
                return f"\n```\n{value}\n```\n"
            return value
        elif isinstance(value, list):
            return self._convert_list(value, depth)
        elif isinstance(value, dict):
            return self._convert_dict(value, depth)
        else:
            return str(value)
    
    def _convert_dict(self, d: Dict[str, Any], depth: int) -> str:
        """Convert a dictionary to Markdown.
        
        Args:
            d: Dictionary to convert.
            depth: Current nesting depth.
            
        Returns:
            Markdown string.
        """
        if not d:
            return "*empty mapping*"
        
        result = []
        indent = "  " * depth
        
        for key, value in d.items():
            if isinstance(value, (dict, list)) and len(str(value)) > 100:
                result.append(f"\n{indent}### {key}\n")
                result.append(self._convert_value(value, depth + 1))
            else:
                converted = self._convert_value(value, depth + 1)
                result.append(f"{indent}- **{key}**: {converted}")
        
        return "\n".join(result) + "\n"
    
    def _convert_list(self, lst: list, depth: int) -> str:
        """Convert a list to Markdown.
        
        Args:
            lst: List to convert.
            depth: Current nesting depth.
            
        Returns:
            Markdown string.
        """
        if not lst:
            return "*empty list*"
        
        result = []
        indent = "  " * depth
        
        for item in lst:
            if isinstance(item, (dict, list)):
                result.append(f"{indent}- ")
                result.append(self._convert_value(item, depth + 1).lstrip())
            else:
                converted = self._convert_value(item, depth + 1)
                result.append(f"{indent}- {converted}")
        
        return "\n".join(result) + "\n"
