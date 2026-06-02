"""Base parser interface for all document parsers."""

from abc import ABC, abstractmethod
from pathlib import Path
from typing import Any, Dict, Optional


class BaseParser(ABC):
    """Abstract base class for document parsers.
    
    All document parsers must inherit from this class and implement
    the parse() method.
    """
    
    # File extensions this parser can handle
    extensions: tuple[str, ...] = ()
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """Initialize the parser with optional configuration.
        
        Args:
            config: Optional configuration dictionary for parser settings.
        """
        self.config = config or {}
    
    @abstractmethod
    def parse(self, content: str, source_path: Optional[Path] = None) -> str:
        """Parse the document content and convert to Markdown.
        
        Args:
            content: The raw content of the document.
            source_path: Optional path to the source file for context.
            
        Returns:
            The Markdown representation of the document.
        """
        pass
    
    @abstractmethod
    def parse_file(self, file_path: Path) -> str:
        """Parse a file and convert to Markdown.
        
        Args:
            file_path: Path to the file to parse.
            
        Returns:
            The Markdown representation of the file.
        """
        pass
    
    def can_parse(self, file_path: Path) -> bool:
        """Check if this parser can handle the given file.
        
        Args:
            file_path: Path to the file to check.
            
        Returns:
            True if this parser can handle the file, False otherwise.
        """
        return file_path.suffix.lower() in self.extensions
    
    def _read_file(self, file_path: Path, encoding: str = "utf-8") -> str:
        """Read file content with proper encoding handling.
        
        Args:
            file_path: Path to the file to read.
            encoding: File encoding to use.
            
        Returns:
            The file content as a string.
        """
        try:
            return file_path.read_text(encoding=encoding)
        except UnicodeDecodeError:
            # Try alternative encodings
            for alt_encoding in ["utf-8-sig", "gbk", "gb2312", "latin-1"]:
                try:
                    return file_path.read_text(encoding=alt_encoding)
                except UnicodeDecodeError:
                    continue
            raise ValueError(f"Cannot decode file: {file_path}")
    
    def _escape_markdown(self, text: str) -> str:
        """Escape special Markdown characters.
        
        Args:
            text: Text to escape.
            
        Returns:
            Escaped text safe for Markdown.
        """
        # Only escape characters that would affect formatting
        escape_chars = ["\\", "`", "*", "_", "{", "}", "[", "]", "(", ")", "#", "+", "-", ".", "!", "|"]
        for char in escape_chars:
            text = text.replace(char, f"\\{char}")
        return text
