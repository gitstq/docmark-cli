"""Tests for JSON parser."""

from pathlib import Path

from docmark.parsers.json_parser import JSONParser


def test_json_parser_simple():
    """Test simple JSON parsing."""
    json_str = '{"name": "Test", "value": 42}'
    parser = JSONParser()
    result = parser.parse(json_str)
    
    assert "**name**:" in result
    assert "Test" in result
    assert "**value**:" in result
    assert "42" in result


def test_json_parser_nested():
    """Test nested JSON parsing."""
    json_str = '{"outer": {"inner": "value"}}'
    parser = JSONParser()
    result = parser.parse(json_str)
    
    assert "outer" in result
    assert "inner" in result
    assert "value" in result


def test_json_parser_array():
    """Test JSON array parsing."""
    json_str = '["item1", "item2", "item3"]'
    parser = JSONParser()
    result = parser.parse(json_str)
    
    assert "- item1" in result
    assert "- item2" in result
    assert "- item3" in result


def test_json_parser_table():
    """Test JSON array of objects to table conversion."""
    json_str = '[{"name": "Alice", "age": 30}, {"name": "Bob", "age": 25}]'
    parser = JSONParser()
    result = parser.parse(json_str)
    
    assert "| name | age |" in result
    assert "| Alice | 30 |" in result
    assert "| Bob | 25 |" in result


def test_json_parser_file(temp_dir, sample_json):
    """Test parsing JSON file."""
    json_file = temp_dir / "test.json"
    json_file.write_text(sample_json)
    
    parser = JSONParser()
    result = parser.parse_file(json_file)
    
    assert "Test Project" in result
    assert "1.0.0" in result


def test_json_parser_invalid():
    """Test handling invalid JSON."""
    invalid_json = '{"name": "Test"'
    parser = JSONParser()
    result = parser.parse(invalid_json)
    
    assert "Error parsing JSON" in result


def test_json_parser_boolean_null():
    """Test boolean and null values."""
    json_str = '{"active": true, "disabled": false, "empty": null}'
    parser = JSONParser()
    result = parser.parse(json_str)
    
    assert "**true**" in result
    assert "**false**" in result
    assert "*null*" in result
