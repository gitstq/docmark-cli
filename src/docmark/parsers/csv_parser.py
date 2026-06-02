"""CSV to Markdown parser."""

import csv
from io import StringIO
from pathlib import Path
from typing import Any, Dict, List, Optional

from docmark.parsers.base import BaseParser


class CSVParser(BaseParser):
    """Parser for CSV/TSV files.
    
    Converts tabular data to Markdown tables with support for:
    - Custom delimiters
    - Header detection
    - Large file handling
    - Multiple output formats
    """
    
    extensions = (".csv", ".tsv", ".tab")
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """Initialize CSV parser.
        
        Args:
            config: Optional configuration with keys:
                - delimiter: CSV delimiter (default: auto-detect)
                - has_header: First row is header (default: True)
                - max_rows: Maximum rows to process (default: None)
                - align: Column alignment ('left', 'center', 'right', default: 'left')
        """
        super().__init__(config)
        self.delimiter = self.config.get("delimiter")
        self.has_header = self.config.get("has_header", True)
        self.max_rows = self.config.get("max_rows")
        self.align = self.config.get("align", "left")
    
    def parse(self, content: str, source_path: Optional[Path] = None) -> str:
        """Parse CSV content and convert to Markdown table.
        
        Args:
            content: Raw CSV content.
            source_path: Optional source file path.
            
        Returns:
            Markdown table string.
        """
        # Auto-detect delimiter if not specified
        delimiter = self.delimiter
        if delimiter is None:
            delimiter = self._detect_delimiter(content)
        
        # Parse CSV
        reader = csv.reader(StringIO(content), delimiter=delimiter)
        rows = list(reader)
        
        if not rows:
            return "*Empty CSV file*"
        
        # Apply max_rows limit
        if self.max_rows:
            rows = rows[:self.max_rows + 1]  # +1 for header
        
        return self._convert_to_table(rows)
    
    def parse_file(self, file_path: Path) -> str:
        """Parse a CSV file.
        
        Args:
            file_path: Path to CSV file.
            
        Returns:
            Markdown table string.
        """
        content = self._read_file(file_path)
        
        # Auto-detect delimiter from file extension
        if self.delimiter is None:
            if file_path.suffix.lower() in (".tsv", ".tab"):
                delimiter = "\t"
            else:
                delimiter = self._detect_delimiter(content)
        else:
            delimiter = self.delimiter
        
        return self.parse(content, file_path)
    
    def _detect_delimiter(self, content: str) -> str:
        """Auto-detect CSV delimiter.
        
        Args:
            content: CSV content.
            
        Returns:
            Detected delimiter character.
        """
        # Check first line for common delimiters
        first_line = content.split("\n")[0]
        
        delimiters = [",", "\t", ";", "|", ":"]
        counts = {d: first_line.count(d) for d in delimiters}
        
        # Return the delimiter with highest count
        return max(counts, key=counts.get) if max(counts.values()) > 0 else ","
    
    def _convert_to_table(self, rows: List[List[str]]) -> str:
        """Convert rows to Markdown table.
        
        Args:
            rows: List of rows (each row is a list of cells).
            
        Returns:
            Markdown table string.
        """
        if not rows:
            return ""
        
        # Normalize row lengths
        max_cols = max(len(row) for row in rows)
        normalized = []
        for row in rows:
            normalized.append(row + [""] * (max_cols - len(row)))
        
        # Separate header and body
        if self.has_header and len(normalized) > 1:
            header = normalized[0]
            body = normalized[1:]
        else:
            header = [f"Col {i+1}" for i in range(max_cols)]
            body = normalized
        
        # Build table
        result = []
        
        # Header row
        result.append("| " + " | ".join(self._escape_cell(cell) for cell in header) + " |")
        
        # Separator row
        separator = self._get_separator(len(header))
        result.append(separator)
        
        # Body rows
        for row in body:
            result.append("| " + " | ".join(self._escape_cell(cell) for cell in row) + " |")
        
        return "\n".join(result) + "\n"
    
    def _get_separator(self, num_cols: int) -> str:
        """Get table separator row based on alignment.
        
        Args:
            num_cols: Number of columns.
            
        Returns:
            Separator string.
        """
        if self.align == "left":
            return "| " + " | ".join(["---"] * num_cols) + " |"
        elif self.align == "center":
            return "| " + " | ".join([":---:"] * num_cols) + " |"
        elif self.align == "right":
            return "| " + " | ".join(["---:"] * num_cols) + " |"
        else:
            return "| " + " | ".join(["---"] * num_cols) + " |"
    
    def _escape_cell(self, cell: str) -> str:
        """Escape special characters in table cell.
        
        Args:
            cell: Cell content.
            
        Returns:
            Escaped cell content.
        """
        # Escape pipe characters
        cell = cell.replace("|", "\\|")
        # Escape newlines
        cell = cell.replace("\n", " ")
        # Trim whitespace
        cell = cell.strip()
        return cell
