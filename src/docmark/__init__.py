"""
DocMark-CLI: A powerful document to Markdown converter.

This package provides a command-line interface for converting various document
formats to Markdown with support for batch processing, custom templates, and more.
"""

__version__ = "1.0.0"
__author__ = "SOLO Agent"
__license__ = "MIT"

from docmark.converter import DocMarkConverter
from docmark.parsers import (
    HTMLParser,
    TextParser,
    JSONParser,
    YAMLParser,
    TOMLParser,
    CSVParser,
)

__all__ = [
    "DocMarkConverter",
    "HTMLParser",
    "TextParser",
    "JSONParser",
    "YAMLParser",
    "TOMLParser",
    "CSVParser",
]
