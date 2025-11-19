# Contributing to 3D Reconstruction Studio

Thank you for your interest in contributing to 3D Reconstruction Studio! This document provides guidelines and instructions for contributing.

## Code of Conduct

### Our Pledge

We pledge to make participation in our project a harassment-free experience for everyone, regardless of age, body size, disability, ethnicity, gender identity and expression, level of experience, nationality, personal appearance, race, religion, or sexual identity and orientation.

### Our Standards

**Positive behavior includes:**
- Using welcoming and inclusive language
- Being respectful of differing viewpoints
- Gracefully accepting constructive criticism
- Focusing on what is best for the community
- Showing empathy towards other community members

**Unacceptable behavior includes:**
- Harassment, trolling, or insulting comments
- Publishing others' private information
- Other conduct which could reasonably be considered inappropriate

## How Can I Contribute?

### Reporting Bugs

Before submitting a bug report:
1. Check the [existing issues](https://github.com/yourusername/3d-reconstruction-from-images/issues)
2. Check the [User Guide](docs/USER_GUIDE.md) for common problems
3. Try to reproduce the issue with the latest version

When submitting a bug report, include:
- **Clear title** describing the issue
- **Detailed description** of the problem
- **Steps to reproduce** the issue
- **Expected behavior** vs actual behavior
- **Screenshots** if applicable
- **System information**:
  - OS version
  - Python version
  - Application version
  - Log files (from `logs/` directory)

### Suggesting Enhancements

Enhancement suggestions are welcome! Please include:
- **Clear title** describing the enhancement
- **Detailed description** of the proposed feature
- **Use cases** explaining why this would be useful
- **Examples** or mockups if applicable

### Pull Requests

#### Getting Started

1. Fork the repository
2. Clone your fork:
   ```bash
   git clone https://github.com/yourusername/3d-reconstruction-from-images.git
   ```
3. Create a virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   ```
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   pip install pytest black pylint  # Dev dependencies
   ```

#### Development Workflow

1. **Create a branch** for your changes:
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make your changes**:
   - Follow the [code style guidelines](#code-style)
   - Add tests for new functionality
   - Update documentation as needed

3. **Test your changes**:
   ```bash
   # Run tests
   pytest tests/

   # Format code
   black src/

   # Check linting
   pylint src/
   ```

4. **Commit your changes**:
   ```bash
   git add .
   git commit -m "Add: Brief description of changes"
   ```
   See [commit message guidelines](#commit-messages)

5. **Push to your fork**:
   ```bash
   git push origin feature/your-feature-name
   ```

6. **Open a Pull Request**:
   - Use a clear title
   - Describe the changes in detail
   - Reference any related issues
   - Include screenshots for UI changes

#### Pull Request Checklist

Before submitting, ensure:
- [ ] Code follows project style guidelines
- [ ] All tests pass
- [ ] New tests added for new functionality
- [ ] Documentation updated (if needed)
- [ ] Commit messages follow guidelines
- [ ] No merge conflicts
- [ ] PR description is clear and complete

## Code Style

### Python Style

We follow [PEP 8](https://pep8.org/) with these specifics:

```python
# Use type hints
def process_data(items: List[str]) -> Dict[str, int]:
    pass

# Meaningful variable names
image_paths = []  # Good
ip = []  # Bad

# Constants in uppercase
MAX_IMAGES = 100
DEFAULT_TIMEOUT = 30

# Docstrings for all public functions
def calculate_distance(point1: np.ndarray, point2: np.ndarray) -> float:
    """
    Calculate Euclidean distance between two points.

    Args:
        point1: First point coordinates
        point2: Second point coordinates

    Returns:
        Euclidean distance as float
    """
    pass
```

### Code Formatting

Use [Black](https://black.readthedocs.io/) for formatting:
```bash
black src/
```

Configuration in `pyproject.toml`:
```toml
[tool.black]
line-length = 100
target-version = ['py310']
```

### Linting

Use [Pylint](https://pylint.org/):
```bash
pylint src/
```

Aim for a score of 8.0 or higher.

## Commit Messages

### Format

```
Type: Brief description (50 chars or less)

More detailed explanation (if needed), wrapped at 72 characters.
Explain the motivation for the change and contrast with previous behavior.

- Bullet points are okay
- Use present tense: "Add" not "Added"
- Reference issues: "Fixes #123" or "Related to #456"
```

### Types

- **Add**: New feature
- **Fix**: Bug fix
- **Update**: Enhancement to existing feature
- **Refactor**: Code restructuring (no behavior change)
- **Docs**: Documentation only changes
- **Test**: Adding or updating tests
- **Build**: Build system or dependency changes
- **Style**: Code style changes (formatting, etc.)

### Examples

Good:
```
Add: Support for XYZ export format

Implement XYZ point cloud export format to support additional
3D modeling software. Includes unit tests and documentation.

Fixes #123
```

Bad:
```
fixed stuff
```

## Testing Guidelines

### Writing Tests

Create tests in `tests/` directory:

```python
import pytest
from src.core.reconstruction_engine import ReconstructionEngine

class TestReconstructionEngine:
    def test_initialization(self):
        """Test engine initializes correctly"""
        engine = ReconstructionEngine()
        assert engine is not None
        assert engine.detector is not None

    def test_load_images_empty_list(self):
        """Test loading with empty image list"""
        engine = ReconstructionEngine()
        result = engine.load_images([])
        assert result is False
```

### Running Tests

```bash
# All tests
pytest tests/

# Specific file
pytest tests/test_reconstruction.py

# With coverage
pytest --cov=src tests/

# Verbose output
pytest -v tests/
```

## Documentation Guidelines

### Updating Documentation

When making changes, update relevant documentation:

- **README.md**: Overview and quick start
- **docs/USER_GUIDE.md**: User-facing features
- **docs/DEVELOPER_GUIDE.md**: Technical details
- **Docstrings**: In-code documentation
- **CHANGELOG.md**: Record all changes

### Documentation Style

- Use clear, concise language
- Include code examples where helpful
- Add screenshots for UI changes
- Keep formatting consistent
- Check spelling and grammar

## Project Structure

Understanding the codebase structure:

```
src/
├── core/           # Core reconstruction logic
├── ui/             # User interface components
├── utils/          # Utility functions
└── main.py         # Application entry point

tests/              # Test files
docs/               # Documentation
build/              # Build scripts
installer/          # Installer configuration
resources/          # Icons, assets
examples/           # Example images
```

## Getting Help

If you need help:
- Check the [Developer Guide](docs/DEVELOPER_GUIDE.md)
- Open a [Discussion](https://github.com/yourusername/3d-reconstruction-from-images/discussions)
- Ask in an issue (label it with "question")

## Recognition

Contributors will be recognized in:
- README.md contributors section
- CHANGELOG.md for their contributions
- GitHub contributors page

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

Thank you for contributing to 3D Reconstruction Studio!
