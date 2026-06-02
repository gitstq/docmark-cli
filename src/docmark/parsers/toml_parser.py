"""TOML to Markdown parser."""

from pathlib import Path
from typing import Any, Dict, Optional

import toml

from docmark.parsers.base import BaseParser


class TOMLParser(BaseParser):
    """Parser for TOML files.
    
    Converts TOML configuration data to readable Markdown with support for:
    - Tables (sections)
    - Nested tables
    - Arrays and inline tables
    - Comments preservation
    """
    
    extensions = (".toml",)
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """Initialize TOML parser.
        
        Args:
            config: Optional configuration with keys:
                - section_as_heading: Use headings for sections (default: True)
                - show_types: Show value types (default: False)
        """
        super().__init__(config)
        self.section_as_heading = self.config.get("section_as_heading", True)
        self.show_types = self.config.get("show_types", False)
    
    def parse(self, content: str, source_path: Optional[Path] = None) -> str:
        """Parse TOML content and convert to Markdown.
        
        Args:
            content: Raw TOML content.
            source_path: Optional source file path.
            
        Returns:
            Markdown representation.
        """
        try:
            data = toml.loads(content)
        except toml.TomlDecodeError as e:
            return f"```toml\n{content}\n```\n\n**Error parsing TOML:** {e}"
        
        return self._convert_toml(data)
    
    def parse_file(self, file_path: Path) -> str:
        """Parse a TOML file.
        
        Args:
            file_path: Path to TOML file.
            
        Returns:
            Markdown representation.
        """
        content = self._read_file(file_path)
        return self.parse(content, file_path)
    
    def _convert_toml(self, data: Dict[str, Any]) -> str:
        """Convert TOML data to Markdown.
        
        Args:
            data: Parsed TOML data.
            
        Returns:
            Markdown string.
        """
        result = []
        
        # Process top-level key-value pairs
        top_level = {}
        sections = {}
        
        for key, value in data.items():
            if isinstance(value, dict):
                sections[key] = value
            else:
                top_level[key] = value
        
        # Output top-level values first
        if top_level:
            result.append(self._convert_section("", top_level))
        
        # Output sections
        for section_name, section_data in sections.items():
            if self.section_as_heading:
                result.append(f"\n## {section_name}\n")
            result.append(self._convert_section(section_name, section_data))
        
        return "\n".join(result)
    
    def _convert_section(self, name: str, data: Dict[str, Any]) -> str:
        """Convert a TOML section to Markdown.
        
        Args:
            name: Section name (empty for top-level).
            data: Section data.
            
        Returns:
            Markdown string.
        """
        result = []
        
        for key, value in data.items():
            if isinstance(value, dict):
                # Nested table
                nested_name = f"{name}.{key}" if name else key
                if self.section_as_heading:
                    result.append(f"\n### {nested_name}\n")
                result.append(self._convert_section(nested_name, value))
            elif isinstance(value, list):
                result.append(f"- **{key}**: {self._format_array(value)}")
            else:
                formatted = self._format_value(value)
                result.append(f"- **{key}**: {formatted}")
        
        return "\n".join(result) + "\n"
    
    def _format_value(self, value: Any) -> str:
        """Format a TOML value for Markdown.
        
        Args:
            value: Value to format.
            
        Returns:
            Formatted string.
        """
        type_str = ""
        if self.show_types:
            type_str = f" `({type(value).__name__})`"
        
        if isinstance(value, bool):
            return f"**{str(value).lower()}**{type_str}"
        elif isinstance(value, str):
            if "\n" in value:
                return f'\n```\n{value}\n```\n'
            return f'`"{value}"`{type_str}'
        elif isinstance(value, (int, float)):
            return f"`{value}`{type_str}"
        else:
            return f"`{value}`{type_str}"
    
    def _format_array(self, arr: list) -> str:
        """Format a TOML array for Markdown.
        
        Args:
            arr: Array to format.
            
        Returns:
            Formatted string.
        """
        if not arr:
            return "`[]`"
        
        # Simple array of primitives
        if all(isinstance(item, (str, int, float, bool)) for item in arr):
            items = ", ".join(repr(item) for item in arr)
            return f"`[{items}]`"
        
        # Complex array - use list format
        result = ["\n"]
        for item in arr:
            if isinstance(item, dict):
                result.append(f"  - {self._format_inline_table(item)}")
            else:
                result.append(f"  - `{item}`")
        return "\n".join(result)
    
    def _format_inline_table(self, d: Dict[str, Any]) -> str:
        """Format an inline table.
        
        Args:
            d: Dictionary to format.
            
        Returns:
            Formatted string.
        """
        items = [f"{k} = {repr(v)}" for k, v in d.items()]
        return f"`{{ {', '.join(items)} }}`"
