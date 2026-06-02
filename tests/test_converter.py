"""Tests for the main converter."""

from pathlib import Path

import pytest

from docmark.converter import DocMarkConverter


def test_converter_html(sample_html):
    """Test HTML conversion."""
    converter = DocMarkConverter()
    result = converter.convert(sample_html, format_hint="html")
    
    assert "# Main Heading" in result


def test_converter_json(sample_json):
    """Test JSON conversion."""
    converter = DocMarkConverter()
    result = converter.convert(sample_json, format_hint="json")
    
    assert "Test Project" in result


def test_converter_yaml(sample_yaml):
    """Test YAML conversion."""
    converter = DocMarkConverter()
    result = converter.convert(sample_yaml, format_hint="yaml")
    
    assert "Test Project" in result


def test_converter_csv(sample_csv):
    """Test CSV conversion."""
    converter = DocMarkConverter()
    result = converter.convert(sample_csv, format_hint="csv")
    
    assert "| name | age | city |" in result


def test_converter_file(temp_dir, sample_html):
    """Test file conversion."""
    html_file = temp_dir / "test.html"
    html_file.write_text(sample_html)
    
    output_file = temp_dir / "test.md"
    
    converter = DocMarkConverter()
    result = converter.convert_file(html_file, output_file)
    
    assert output_file.exists()
    assert "# Main Heading" in result


def test_converter_directory(temp_dir):
    """Test directory batch conversion."""
    # Create test files
    (temp_dir / "file1.html").write_text("<h1>Test 1</h1>")
    (temp_dir / "file2.json").write_text('{"name": "Test 2"}')
    
    output_dir = temp_dir / "output"
    
    converter = DocMarkConverter()
    results = converter.convert_directory(temp_dir, output_dir)
    
    assert len(results) == 2
    assert (output_dir / "file1.md").exists()
    assert (output_dir / "file2.md").exists()


def test_converter_unsupported_format(temp_dir):
    """Test handling unsupported format."""
    unknown_file = temp_dir / "test.xyz"
    unknown_file.write_text("some content")
    
    converter = DocMarkConverter()
    
    with pytest.raises(ValueError, match="Unsupported"):
        converter.convert_file(unknown_file)


def test_converter_template(temp_dir):
    """Test template application."""
    json_file = temp_dir / "test.json"
    json_file.write_text('{"name": "Test"}')
    
    template = "# {filename}\n\n{content}"
    
    converter = DocMarkConverter()
    result = converter.convert_file(json_file, template=template)
    
    assert "# test.json" in result


def test_converter_get_supported_extensions():
    """Test getting supported extensions."""
    converter = DocMarkConverter()
    extensions = converter.get_supported_extensions()
    
    assert ".html" in extensions
    assert ".json" in extensions
    assert ".yaml" in extensions
    assert ".csv" in extensions


def test_converter_custom_parser(temp_dir):
    """Test registering custom parser."""
    from docmark.parsers.base import BaseParser
    
    class CustomParser(BaseParser):
        extensions = (".custom",)
        
        def parse(self, content, source_path=None):
            return f"Custom: {content}"
        
        def parse_file(self, file_path):
            return self.parse(self._read_file(file_path))
    
    converter = DocMarkConverter()
    converter.register_parser(".custom", CustomParser())
    
    assert ".custom" in converter.get_supported_extensions()


def test_converter_file_not_found():
    """Test handling non-existent file."""
    converter = DocMarkConverter()
    
    with pytest.raises(FileNotFoundError):
        converter.convert_file(Path("/nonexistent/file.html"))
