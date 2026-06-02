"""Tests for CSV parser."""

from pathlib import Path

from docmark.parsers.csv_parser import CSVParser


def test_csv_parser_basic(sample_csv):
    """Test basic CSV parsing."""
    parser = CSVParser()
    result = parser.parse(sample_csv)
    
    assert "| name | age | city |" in result
    assert "| --- | --- | --- |" in result
    assert "| Alice | 30 | New York |" in result


def test_csv_parser_no_header():
    """Test CSV without header."""
    csv_str = "Alice,30\nBob,25"
    parser = CSVParser(config={"has_header": False})
    result = parser.parse(csv_str)
    
    assert "| Col 1 | Col 2 |" in result
    assert "| Alice | 30 |" in result


def test_csv_parser_custom_delimiter():
    """Test CSV with custom delimiter."""
    csv_str = "name;age\nAlice;30\nBob;25"
    parser = CSVParser(config={"delimiter": ";"})
    result = parser.parse(csv_str)
    
    assert "| name | age |" in result
    assert "| Alice | 30 |" in result


def test_csv_parser_tsv():
    """Test TSV parsing."""
    tsv_str = "name\tage\nAlice\t30\nBob\t25"
    parser = CSVParser()
    result = parser.parse(tsv_str)
    
    assert "| name | age |" in result
    assert "| Alice | 30 |" in result


def test_csv_parser_file(temp_dir, sample_csv):
    """Test parsing CSV file."""
    csv_file = temp_dir / "test.csv"
    csv_file.write_text(sample_csv)
    
    parser = CSVParser()
    result = parser.parse_file(csv_file)
    
    assert "| name | age | city |" in result


def test_csv_parser_alignment():
    """Test table alignment options."""
    csv_str = "name,age\nAlice,30"
    
    # Left alignment (default)
    parser_left = CSVParser(config={"align": "left"})
    result_left = parser_left.parse(csv_str)
    assert "| --- | --- |" in result_left
    
    # Center alignment
    parser_center = CSVParser(config={"align": "center"})
    result_center = parser_center.parse(csv_str)
    assert "| :---: | :---: |" in result_center
    
    # Right alignment
    parser_right = CSVParser(config={"align": "right"})
    result_right = parser_right.parse(csv_str)
    assert "| ---: | ---: |" in result_right


def test_csv_parser_max_rows():
    """Test max rows limit."""
    csv_str = "name\nA\nB\nC\nD\nE"
    parser = CSVParser(config={"max_rows": 3})
    result = parser.parse(csv_str)
    
    # Should have header + 3 rows
    lines = [l for l in result.split("\n") if l.startswith("|") and "name" not in l and "---" not in l]
    assert len(lines) == 3


def test_csv_parser_empty():
    """Test empty CSV handling."""
    parser = CSVParser()
    result = parser.parse("")
    
    assert "Empty" in result
