"""Tests for HTML parser."""

from pathlib import Path

from docmark.parsers.html import HTMLParser


def test_html_parser_basic(sample_html):
    """Test basic HTML parsing."""
    parser = HTMLParser()
    result = parser.parse(sample_html)
    
    assert "# Main Heading" in result
    assert "**bold**" in result
    assert "*italic*" in result
    assert "## Subheading" in result
    assert "- Item 1" in result
    assert "[Example Link](https://example.com)" in result


def test_html_parser_table():
    """Test HTML table conversion."""
    html = """
    <table>
        <thead>
            <tr><th>Name</th><th>Age</th></tr>
        </thead>
        <tbody>
            <tr><td>Alice</td><td>30</td></tr>
            <tr><td>Bob</td><td>25</td></tr>
        </tbody>
    </table>
    """
    parser = HTMLParser()
    result = parser.parse(html)
    
    assert "| Name | Age |" in result
    assert "| --- | --- |" in result
    assert "| Alice | 30 |" in result


def test_html_parser_code_block():
    """Test code block conversion."""
    html = '<pre><code class="language-python">print("Hello")</code></pre>'
    parser = HTMLParser()
    result = parser.parse(html)
    
    assert "```python" in result
    assert 'print("Hello")' in result
    assert "```" in result


def test_html_parser_file(temp_dir, sample_html):
    """Test parsing HTML file."""
    html_file = temp_dir / "test.html"
    html_file.write_text(sample_html)
    
    parser = HTMLParser()
    result = parser.parse_file(html_file)
    
    assert "# Main Heading" in result


def test_html_parser_no_links():
    """Test HTML parsing without preserving links."""
    html = '<a href="https://example.com">Example</a>'
    parser = HTMLParser(config={"preserve_links": False})
    result = parser.parse(html)
    
    assert "Example" in result
    assert "https://example.com" not in result


def test_html_parser_no_images():
    """Test HTML parsing without preserving images."""
    html = '<img src="image.png" alt="Test Image">'
    parser = HTMLParser(config={"preserve_images": False})
    result = parser.parse(html)
    
    assert "Test Image" not in result
    assert "image.png" not in result
