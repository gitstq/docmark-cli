"""Tests for CLI commands."""

from pathlib import Path
from click.testing import CliRunner

from docmark.cli import main


def test_cli_version():
    """Test version flag."""
    runner = CliRunner()
    result = runner.invoke(main, ["--version"])
    
    assert result.exit_code == 0
    assert "DocMark-CLI" in result.output


def test_cli_help():
    """Test help output."""
    runner = CliRunner()
    result = runner.invoke(main, ["--help"])
    
    assert result.exit_code == 0
    assert "Convert documents to Markdown" in result.output


def test_cli_convert(temp_dir):
    """Test convert command."""
    html_file = temp_dir / "test.html"
    html_file.write_text("<h1>Test</h1>")
    
    runner = CliRunner()
    result = runner.invoke(main, ["convert", str(html_file)])
    
    assert result.exit_code == 0
    assert "# Test" in result.output


def test_cli_convert_output(temp_dir):
    """Test convert command with output file."""
    html_file = temp_dir / "test.html"
    html_file.write_text("<h1>Test</h1>")
    
    output_file = temp_dir / "output.md"
    
    runner = CliRunner()
    result = runner.invoke(main, ["convert", str(html_file), "-o", str(output_file)])
    
    assert result.exit_code == 0
    assert output_file.exists()
    assert "# Test" in output_file.read_text()


def test_cli_formats():
    """Test formats command."""
    runner = CliRunner()
    result = runner.invoke(main, ["formats"])
    
    assert result.exit_code == 0
    assert "HTML" in result.output
    assert "JSON" in result.output
    assert "YAML" in result.output


def test_cli_info(temp_dir):
    """Test info command."""
    html_file = temp_dir / "test.html"
    html_file.write_text("<h1>Test</h1>")
    
    runner = CliRunner()
    result = runner.invoke(main, ["info", str(html_file)])
    
    assert result.exit_code == 0
    assert "test.html" in result.output
    assert "Supported format" in result.output


def test_cli_batch(temp_dir):
    """Test batch command."""
    input_dir = temp_dir / "input"
    output_dir = temp_dir / "output"
    
    input_dir.mkdir()
    
    (input_dir / "file1.html").write_text("<h1>Test 1</h1>")
    (input_dir / "file2.json").write_text('{"name": "Test 2"}')
    
    runner = CliRunner()
    result = runner.invoke(main, ["batch", str(input_dir), str(output_dir)])
    
    assert result.exit_code == 0
    assert (output_dir / "file1.md").exists()
    assert (output_dir / "file2.md").exists()


def test_cli_convert_file_not_found():
    """Test convert with non-existent file."""
    runner = CliRunner()
    result = runner.invoke(main, ["convert", "/nonexistent/file.html"])
    
    assert result.exit_code != 0
