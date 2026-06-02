# Contributing to DocMark-CLI

First off, thank you for considering contributing to DocMark-CLI! It's people like you that make this tool better for everyone.

## 🌟 Ways to Contribute

- **Bug Reports**: Submit issues for any bugs you find
- **Feature Requests**: Suggest new features or improvements
- **Documentation**: Help improve or translate documentation
- **Code**: Submit pull requests for bug fixes or new features

## 🐛 Bug Reports

When submitting a bug report, please include:

1. **Description**: A clear description of the bug
2. **Steps to Reproduce**: Detailed steps to reproduce the issue
3. **Expected Behavior**: What you expected to happen
4. **Actual Behavior**: What actually happened
5. **Environment**: 
   - OS (Windows/macOS/Linux)
   - Python version
   - DocMark-CLI version
6. **Screenshots**: If applicable

## 💡 Feature Requests

For feature requests, please describe:

1. **Problem**: What problem does this feature solve?
2. **Solution**: Your proposed solution
3. **Alternatives**: Any alternative solutions you've considered
4. **Use Case**: How would this feature be used?

## 🔀 Pull Requests

### Before You Start

1. Check if there's an existing issue for your change
2. If not, create one to discuss the proposed changes
3. Wait for feedback before starting work

### Development Setup

```bash
# Clone the repository
git clone https://github.com/gitstq/docmark-cli.git
cd docmark-cli

# Create a virtual environment
python -m venv venv
source venv/bin/activate  # Linux/macOS
# or venv\Scripts\activate  # Windows

# Install development dependencies
pip install -e ".[dev]"

# Run tests to verify setup
pytest
```

### Coding Standards

- Follow PEP 8 style guidelines
- Use type hints for function parameters and return values
- Write docstrings for all public functions and classes
- Keep functions small and focused
- Write tests for new functionality

### Commit Messages

We use [Conventional Commits](https://www.conventionalcommits.org/):

- `feat:` - New feature
- `fix:` - Bug fix
- `docs:` - Documentation changes
- `style:` - Code style changes (formatting, etc.)
- `refactor:` - Code refactoring
- `test:` - Adding or updating tests
- `chore:` - Build process or auxiliary tool changes

Example: `feat: add PDF support for document conversion`

### Pull Request Process

1. Create a feature branch from `main`
2. Make your changes
3. Add or update tests
4. Ensure all tests pass: `pytest`
5. Update documentation if needed
6. Submit a pull request

### Code Review

All submissions require review before being merged:

- Be patient and respectful
- Address all review comments
- Keep discussions focused on the code

## 📚 Documentation

- Update README.md for user-facing changes
- Add docstrings for new functions/classes
- Update CLI help text for new commands/options

## 🧪 Testing

Run tests with:

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=docmark --cov-report=html

# Run specific test file
pytest tests/test_html_parser.py
```

## 📝 License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

Thank you for contributing! 🎉
