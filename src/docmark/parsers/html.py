"""HTML to Markdown parser."""

import re
from pathlib import Path
from typing import Any, Dict, Optional

from bs4 import BeautifulSoup

from docmark.parsers.base import BaseParser


class HTMLParser(BaseParser):
    """Parser for HTML documents.
    
    Converts HTML content to clean Markdown with support for:
    - Headers (h1-h6)
    - Paragraphs and text formatting
    - Lists (ordered and unordered)
    - Tables
    - Code blocks
    - Links and images
    - Blockquotes
    """
    
    extensions = (".html", ".htm", ".xhtml")
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """Initialize HTML parser.
        
        Args:
            config: Optional configuration with keys:
                - preserve_links: Keep links as-is (default: True)
                - preserve_images: Keep images as-is (default: True)
                - code_block_style: 'fenced' or 'indented' (default: 'fenced')
                - heading_style: 'atx' (#) or 'setext' (underline) (default: 'atx')
        """
        super().__init__(config)
        self.preserve_links = self.config.get("preserve_links", True)
        self.preserve_images = self.config.get("preserve_images", True)
        self.code_block_style = self.config.get("code_block_style", "fenced")
        self.heading_style = self.config.get("heading_style", "atx")
    
    def parse(self, content: str, source_path: Optional[Path] = None) -> str:
        """Parse HTML content and convert to Markdown.
        
        Args:
            content: Raw HTML content.
            source_path: Optional source file path.
            
        Returns:
            Markdown representation.
        """
        soup = BeautifulSoup(content, "html.parser")
        
        # Remove script and style elements
        for element in soup.find_all(["script", "style", "nav", "footer", "header"]):
            element.decompose()
        
        # Convert to Markdown
        markdown = self._convert_element(soup)
        
        # Clean up extra whitespace
        markdown = re.sub(r"\n{3,}", "\n\n", markdown)
        markdown = markdown.strip()
        
        return markdown
    
    def parse_file(self, file_path: Path) -> str:
        """Parse an HTML file.
        
        Args:
            file_path: Path to HTML file.
            
        Returns:
            Markdown representation.
        """
        content = self._read_file(file_path)
        return self.parse(content, file_path)
    
    def _convert_element(self, element: Any, depth: int = 0) -> str:
        """Recursively convert HTML elements to Markdown.
        
        Args:
            element: BeautifulSoup element.
            depth: Current nesting depth.
            
        Returns:
            Markdown string.
        """
        if isinstance(element, str):
            return str(element)
        
        if not hasattr(element, "name"):
            return str(element)
        
        tag_name = element.name
        
        # Handle different element types
        converters = {
            "h1": lambda e: self._convert_heading(e, 1),
            "h2": lambda e: self._convert_heading(e, 2),
            "h3": lambda e: self._convert_heading(e, 3),
            "h4": lambda e: self._convert_heading(e, 4),
            "h5": lambda e: self._convert_heading(e, 5),
            "h6": lambda e: self._convert_heading(e, 6),
            "p": self._convert_paragraph,
            "br": lambda e: "\n",
            "hr": lambda e: "\n---\n",
            "a": self._convert_link,
            "img": self._convert_image,
            "ul": self._convert_unordered_list,
            "ol": self._convert_ordered_list,
            "li": self._convert_list_item,
            "blockquote": self._convert_blockquote,
            "pre": self._convert_code_block,
            "code": self._convert_inline_code,
            "strong": self._convert_strong,
            "b": self._convert_strong,
            "em": self._convert_emphasis,
            "i": self._convert_emphasis,
            "table": self._convert_table,
            "thead": lambda e: "",
            "tbody": lambda e: "",
            "tr": self._convert_table_row,
            "th": self._convert_table_cell,
            "td": self._convert_table_cell,
            "div": self._convert_div,
            "span": self._convert_span,
        }
        
        if tag_name in converters:
            return converters[tag_name](element)
        
        # Default: process children
        return self._process_children(element)
    
    def _convert_heading(self, element: Any, level: int) -> str:
        """Convert heading element to Markdown."""
        text = element.get_text().strip()
        if self.heading_style == "atx":
            return f"\n{'#' * level} {text}\n"
        else:
            underline = "=" if level == 1 else "-"
            return f"\n{text}\n{underline * len(text)}\n"
    
    def _convert_paragraph(self, element: Any) -> str:
        """Convert paragraph element to Markdown."""
        text = element.get_text().strip()
        return f"\n{text}\n" if text else ""
    
    def _convert_link(self, element: Any) -> str:
        """Convert anchor element to Markdown link."""
        if not self.preserve_links:
            return element.get_text()
        
        text = element.get_text().strip()
        href = element.get("href", "")
        title = element.get("title", "")
        
        if title:
            return f'[{text}]({href} "{title}")'
        return f"[{text}]({href})"
    
    def _convert_image(self, element: Any) -> str:
        """Convert img element to Markdown image."""
        if not self.preserve_images:
            return ""
        
        alt = element.get("alt", "")
        src = element.get("src", "")
        title = element.get("title", "")
        
        if title:
            return f'![{alt}]({src} "{title}")'
        return f"![{alt}]({src})"
    
    def _convert_unordered_list(self, element: Any) -> str:
        """Convert unordered list to Markdown."""
        items = []
        for li in element.find_all("li", recursive=False):
            text = li.get_text().strip()
            items.append(f"- {text}")
        return "\n" + "\n".join(items) + "\n"
    
    def _convert_ordered_list(self, element: Any) -> str:
        """Convert ordered list to Markdown."""
        items = []
        for i, li in enumerate(element.find_all("li", recursive=False), 1):
            text = li.get_text().strip()
            items.append(f"{i}. {text}")
        return "\n" + "\n".join(items) + "\n"
    
    def _convert_list_item(self, element: Any) -> str:
        """Convert list item (handled by parent list)."""
        return element.get_text().strip()
    
    def _convert_blockquote(self, element: Any) -> str:
        """Convert blockquote to Markdown."""
        text = element.get_text().strip()
        lines = text.split("\n")
        quoted = "\n".join(f"> {line}" for line in lines)
        return f"\n{quoted}\n"
    
    def _convert_code_block(self, element: Any) -> str:
        """Convert pre element to Markdown code block."""
        code = element.find("code")
        text = code.get_text() if code else element.get_text()
        
        if self.code_block_style == "fenced":
            # Try to detect language
            lang = ""
            if code and code.get("class"):
                classes = code.get("class", [])
                for cls in classes:
                    if cls.startswith("language-"):
                        lang = cls.replace("language-", "")
                        break
            return f"\n```{lang}\n{text}\n```\n"
        else:
            indented = "\n".join(f"    {line}" for line in text.split("\n"))
            return f"\n{indented}\n"
    
    def _convert_inline_code(self, element: Any) -> str:
        """Convert code element to inline Markdown code."""
        text = element.get_text()
        return f"`{text}`"
    
    def _convert_strong(self, element: Any) -> str:
        """Convert strong/b element to Markdown bold."""
        text = element.get_text()
        return f"**{text}**"
    
    def _convert_emphasis(self, element: Any) -> str:
        """Convert em/i element to Markdown italic."""
        text = element.get_text()
        return f"*{text}*"
    
    def _convert_table(self, element: Any) -> str:
        """Convert table element to Markdown table."""
        rows = []
        headers = []
        
        # Get headers
        thead = element.find("thead")
        if thead:
            for th in thead.find_all("th"):
                headers.append(th.get_text().strip())
        
        # Get body rows
        tbody = element.find("tbody") or element
        for tr in tbody.find_all("tr"):
            cells = []
            for cell in tr.find_all(["th", "td"]):
                cells.append(cell.get_text().strip())
            if cells:
                if not headers and tr.find("th"):
                    headers = cells
                else:
                    rows.append(cells)
        
        if not headers and rows:
            headers = rows.pop(0)
        
        if not headers:
            return ""
        
        # Build Markdown table
        result = []
        result.append("| " + " | ".join(headers) + " |")
        result.append("| " + " | ".join(["---"] * len(headers)) + " |")
        for row in rows:
            # Pad row if needed
            while len(row) < len(headers):
                row.append("")
            result.append("| " + " | ".join(row[:len(headers)]) + " |")
        
        return "\n" + "\n".join(result) + "\n"
    
    def _convert_table_row(self, element: Any) -> str:
        """Convert table row (handled by table converter)."""
        return ""
    
    def _convert_table_cell(self, element: Any) -> str:
        """Convert table cell (handled by table converter)."""
        return element.get_text().strip()
    
    def _convert_div(self, element: Any) -> str:
        """Convert div element (process children)."""
        return self._process_children(element)
    
    def _convert_span(self, element: Any) -> str:
        """Convert span element (process children)."""
        return self._process_children(element)
    
    def _process_children(self, element: Any) -> str:
        """Process all children of an element."""
        result = []
        for child in element.children:
            result.append(self._convert_element(child))
        return "".join(result)
