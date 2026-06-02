"""Main converter module for DocMark-CLI."""

import re
from pathlib import Path
from typing import Any, Dict, List, Optional, Type

from docmark.parsers import (
    BaseParser,
    CSVParser,
    HTMLParser,
    JSONParser,
    TextParser,
    TOMLParser,
    YAMLParser,
)


class DocMarkConverter:
    """Main converter class for document to Markdown conversion.
    
    This class provides a unified interface for converting various document
    formats to Markdown. It supports:
    - HTML/HTM files
    - JSON/JSONC/JSON5 files
    - YAML/YML files
    - TOML files
    - CSV/TSV files
    - Plain text files
    
    Features:
    - Auto-detect file format
    - Batch processing
    - Custom parser configuration
    - Template support
    """
    
    # Default parser registry
    DEFAULT_PARSERS: Dict[str, Type[BaseParser]] = {
        ".html": HTMLParser,
        ".htm": HTMLParser,
        ".xhtml": HTMLParser,
        ".json": JSONParser,
        ".jsonc": JSONParser,
        ".json5": JSONParser,
        ".yaml": YAMLParser,
        ".yml": YAMLParser,
        ".toml": TOMLParser,
        ".csv": CSVParser,
        ".tsv": CSVParser,
        ".tab": CSVParser,
        ".txt": TextParser,
        ".text": TextParser,
        ".md": TextParser,
        ".markdown": TextParser,
    }
    
    def __init__(
        self,
        config: Optional[Dict[str, Any]] = None,
        custom_parsers: Optional[Dict[str, Type[BaseParser]]] = None,
    ):
        """Initialize the converter.
        
        Args:
            config: Global configuration for all parsers.
            custom_parsers: Custom parser classes for specific extensions.
        """
        self.config = config or {}
        self.parsers: Dict[str, BaseParser] = {}
        
        # Initialize default parsers
        for ext, parser_class in self.DEFAULT_PARSERS.items():
            self.parsers[ext] = parser_class(self.config.get("parser_config", {}))
        
        # Override with custom parsers
        if custom_parsers:
            for ext, parser_class in custom_parsers.items():
                self.parsers[ext.lower()] = parser_class(
                    self.config.get("parser_config", {})
                )
    
    def convert(
        self,
        content: str,
        source_path: Optional[Path] = None,
        format_hint: Optional[str] = None,
    ) -> str:
        """Convert content to Markdown.
        
        Args:
            content: Raw content to convert.
            source_path: Optional source file path for format detection.
            format_hint: Optional format hint (e.g., 'html', 'json').
            
        Returns:
            Markdown representation.
            
        Raises:
            ValueError: If format cannot be determined.
        """
        # Determine format
        ext = self._detect_format(content, source_path, format_hint)
        
        if ext not in self.parsers:
            # Default to text parser
            ext = ".txt"
        
        parser = self.parsers[ext]
        return parser.parse(content, source_path)
    
    def convert_file(
        self,
        input_path: Path,
        output_path: Optional[Path] = None,
        template: Optional[str] = None,
    ) -> str:
        """Convert a file to Markdown.
        
        Args:
            input_path: Path to input file.
            output_path: Optional output file path. If not provided, returns string.
            template: Optional template to wrap the output.
            
        Returns:
            Markdown representation.
            
        Raises:
            FileNotFoundError: If input file doesn't exist.
            ValueError: If format is not supported.
        """
        if not input_path.exists():
            raise FileNotFoundError(f"Input file not found: {input_path}")
        
        ext = input_path.suffix.lower()
        
        if ext not in self.parsers:
            raise ValueError(f"Unsupported file format: {ext}")
        
        parser = self.parsers[ext]
        markdown = parser.parse_file(input_path)
        
        # Apply template if provided
        if template:
            markdown = self._apply_template(markdown, template, input_path)
        
        # Write to output file if specified
        if output_path:
            output_path.parent.mkdir(parents=True, exist_ok=True)
            output_path.write_text(markdown, encoding="utf-8")
        
        return markdown
    
    def convert_directory(
        self,
        input_dir: Path,
        output_dir: Path,
        recursive: bool = True,
        extensions: Optional[List[str]] = None,
        template: Optional[str] = None,
    ) -> Dict[Path, Path]:
        """Convert all supported files in a directory.
        
        Args:
            input_dir: Input directory path.
            output_dir: Output directory path.
            recursive: Process subdirectories recursively.
            extensions: List of file extensions to process. If None, process all supported.
            template: Optional template to wrap outputs.
            
        Returns:
            Dictionary mapping input paths to output paths.
        """
        if not input_dir.exists():
            raise FileNotFoundError(f"Input directory not found: {input_dir}")
        
        output_dir.mkdir(parents=True, exist_ok=True)
        
        # Determine which extensions to process
        if extensions:
            exts = [e.lower() if e.startswith(".") else f".{e.lower()}" for e in extensions]
        else:
            exts = list(self.parsers.keys())
        
        results = {}
        
        # Get all files to process
        if recursive:
            pattern = "**/*"
        else:
            pattern = "*"
        
        for file_path in input_dir.glob(pattern):
            if not file_path.is_file():
                continue
            
            if file_path.suffix.lower() not in exts:
                continue
            
            # Calculate output path
            relative = file_path.relative_to(input_dir)
            output_path = output_dir / relative.with_suffix(".md")
            
            try:
                self.convert_file(file_path, output_path, template)
                results[file_path] = output_path
            except Exception as e:
                print(f"Error converting {file_path}: {e}")
        
        return results
    
    def _detect_format(
        self,
        content: str,
        source_path: Optional[Path],
        format_hint: Optional[str],
    ) -> str:
        """Detect the format of the content.
        
        Args:
            content: Content to analyze.
            source_path: Optional source file path.
            format_hint: Optional format hint.
            
        Returns:
            File extension (with dot) representing the format.
        """
        # Use format hint if provided
        if format_hint:
            hint = format_hint.lower()
            if not hint.startswith("."):
                hint = f".{hint}"
            return hint
        
        # Use file extension if available
        if source_path:
            return source_path.suffix.lower()
        
        # Try to detect from content
        return self._detect_from_content(content)
    
    def _detect_from_content(self, content: str) -> str:
        """Detect format from content analysis.
        
        Args:
            content: Content to analyze.
            
        Returns:
            Detected file extension.
        """
        stripped = content.strip()
        
        # Check for HTML
        if stripped.startswith("<") and (stripped.endswith(">") or "</html>" in stripped.lower()):
            return ".html"
        
        # Check for JSON
        if stripped.startswith("{") or stripped.startswith("["):
            return ".json"
        
        # Check for YAML
        if re.match(r"^[\w-]+:\s*", stripped, re.MULTILINE):
            return ".yaml"
        
        # Check for TOML
        if re.match(r"^\[[\w.]+\]", stripped, re.MULTILINE):
            return ".toml"
        
        # Default to text
        return ".txt"
    
    def _apply_template(self, content: str, template: str, source_path: Path) -> str:
        """Apply a template to the converted content.
        
        Args:
            content: Converted Markdown content.
            template: Template string with placeholders.
            source_path: Source file path.
            
        Returns:
            Templated content.
        """
        # Replace placeholders
        result = template.replace("{{content}}", content)
        result = result.replace("{{filename}}", source_path.name)
        result = result.replace("{{basename}}", source_path.stem)
        result = result.replace("{{extension}}", source_path.suffix)
        
        return result
    
    def get_supported_extensions(self) -> List[str]:
        """Get list of supported file extensions.
        
        Returns:
            List of supported extensions (with dots).
        """
        return list(self.parsers.keys())
    
    def register_parser(self, extension: str, parser: BaseParser) -> None:
        """Register a custom parser for an extension.
        
        Args:
            extension: File extension (with or without dot).
            parser: Parser instance.
        """
        ext = extension.lower()
        if not ext.startswith("."):
            ext = f".{ext}"
        self.parsers[ext] = parser
