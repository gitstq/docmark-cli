"""Plain text parser."""

from pathlib import Path
from typing import Any, Dict, Optional

from docmark.parsers.base import BaseParser


class TextParser(BaseParser):
    """Parser for plain text files.
    
    Converts plain text to Markdown with smart formatting:
    - Detects and formats URLs as links
    - Detects and formats email addresses
    - Preserves paragraph structure
    - Optional: auto-detect lists and headings
    """
    
    extensions = (".txt", ".text", ".md", ".markdown")
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """Initialize text parser.
        
        Args:
            config: Optional configuration with keys:
                - auto_link: Convert URLs to links (default: True)
                - auto_email: Convert emails to mailto links (default: True)
                - detect_lists: Auto-detect list patterns (default: True)
                - detect_headings: Auto-detect heading patterns (default: False)
        """
        super().__init__(config)
        self.auto_link = self.config.get("auto_link", True)
        self.auto_email = self.config.get("auto_email", True)
        self.detect_lists = self.config.get("detect_lists", True)
        self.detect_headings = self.config.get("detect_headings", False)
    
    def parse(self, content: str, source_path: Optional[Path] = None) -> str:
        """Parse plain text content.
        
        Args:
            content: Raw text content.
            source_path: Optional source file path.
            
        Returns:
            Markdown representation.
        """
        lines = content.split("\n")
        result = []
        
        for line in lines:
            processed = self._process_line(line)
            result.append(processed)
        
        return "\n".join(result)
    
    def parse_file(self, file_path: Path) -> str:
        """Parse a text file.
        
        Args:
            file_path: Path to text file.
            
        Returns:
            Markdown representation.
        """
        content = self._read_file(file_path)
        return self.parse(content, file_path)
    
    def _process_line(self, line: str) -> str:
        """Process a single line of text.
        
        Args:
            line: Single line of text.
            
        Returns:
            Processed line.
        """
        # Auto-detect headings (lines ending with colon or all caps)
        if self.detect_headings:
            if line.strip().endswith(":") and len(line.strip()) > 3:
                text = line.strip().rstrip(":")
                return f"\n## {text}\n"
            if line.isupper() and len(line.strip()) > 3:
                return f"\n# {line.strip()}\n"
        
        # Auto-detect list items
        if self.detect_lists:
            stripped = line.strip()
            # Check for numbered list
            if stripped and stripped[0].isdigit() and ". " in stripped:
                return line
            # Check for bullet list
            if stripped.startswith(("- ", "* ", "+ ")):
                return line
        
        # Auto-link URLs
        if self.auto_link:
            line = self._auto_link_urls(line)
        
        # Auto-link emails
        if self.auto_email:
            line = self._auto_link_emails(line)
        
        return line
    
    def _auto_link_urls(self, text: str) -> str:
        """Convert URLs to Markdown links."""
        import re
        url_pattern = r'(https?://[^\s<>"{}|\\^`\[\]]+)'
        return re.sub(url_pattern, r'[\1](\1)', text)
    
    def _auto_link_emails(self, text: str) -> str:
        """Convert email addresses to mailto links."""
        import re
        email_pattern = r'([a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,})'
        return re.sub(email_pattern, r'[\1](mailto:\1)', text)
