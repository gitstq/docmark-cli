"""Test configuration and fixtures."""

import pytest
from pathlib import Path
import tempfile
import shutil


@pytest.fixture
def temp_dir():
    """Create a temporary directory for tests."""
    dir_path = Path(tempfile.mkdtemp())
    yield dir_path
    shutil.rmtree(dir_path)


@pytest.fixture
def sample_html():
    """Sample HTML content for testing."""
    return """
<!DOCTYPE html>
<html>
<head>
    <title>Test Document</title>
</head>
<body>
    <h1>Main Heading</h1>
    <p>This is a <strong>bold</strong> paragraph with <em>italic</em> text.</p>
    <h2>Subheading</h2>
    <ul>
        <li>Item 1</li>
        <li>Item 2</li>
        <li>Item 3</li>
    </ul>
    <a href="https://example.com">Example Link</a>
    <pre><code class="language-python">print("Hello, World!")</code></pre>
</body>
</html>
"""


@pytest.fixture
def sample_json():
    """Sample JSON content for testing."""
    return """
{
    "name": "Test Project",
    "version": "1.0.0",
    "dependencies": {
        "click": ">=8.0.0",
        "rich": ">=13.0.0"
    },
    "authors": [
        {"name": "Alice", "email": "alice@example.com"},
        {"name": "Bob", "email": "bob@example.com"}
    ]
}
"""


@pytest.fixture
def sample_yaml():
    """Sample YAML content for testing."""
    return """
name: Test Project
version: 1.0.0
settings:
  debug: true
  log_level: info
features:
  - feature1
  - feature2
  - feature3
"""


@pytest.fixture
def sample_csv():
    """Sample CSV content for testing."""
    return """name,age,city
Alice,30,New York
Bob,25,Los Angeles
Charlie,35,Chicago
"""


@pytest.fixture
def sample_toml():
    """Sample TOML content for testing."""
    return """
[project]
name = "test-project"
version = "1.0.0"

[dependencies]
click = ">=8.0.0"
rich = ">=13.0.0"

[[authors]]
name = "Alice"
email = "alice@example.com"
"""
