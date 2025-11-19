# 3D Reconstruction Studio - Developer Guide

## Table of Contents
1. [Development Setup](#development-setup)
2. [Architecture Overview](#architecture-overview)
3. [Code Structure](#code-structure)
4. [Building and Deployment](#building-and-deployment)
5. [Testing](#testing)
6. [Contributing](#contributing)

## Development Setup

### Prerequisites
- Python 3.10 or later
- Git
- Visual Studio Code (recommended) or PyCharm
- Windows 10/11 for Windows-specific testing

### Environment Setup

#### 1. Clone Repository
```bash
git clone https://github.com/yourusername/3d-reconstruction-from-images.git
cd 3d-reconstruction-from-images
```

#### 2. Create Virtual Environment
```bash
# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (Linux/Mac)
source venv/bin/activate
```

#### 3. Install Dependencies
```bash
# Install all dependencies
pip install -r requirements.txt

# For development, also install:
pip install pytest black pylint mypy
```

#### 4. Run Application
```bash
python src/main.py
```

### IDE Configuration

#### Visual Studio Code
Recommended extensions:
- Python (Microsoft)
- Pylance
- Black Formatter
- GitLens

`.vscode/settings.json`:
```json
{
    "python.linting.enabled": true,
    "python.linting.pylintEnabled": true,
    "python.formatting.provider": "black",
    "editor.formatOnSave": true,
    "python.testing.pytestEnabled": true
}
```

## Architecture Overview

### High-Level Architecture

```
┌─────────────────────────────────────────┐
│         User Interface (PyQt6)          │
│         src/ui/main_window.py           │
└────────────────┬────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────────┐
│      Reconstruction Engine              │
│   src/core/reconstruction_engine.py     │
└────────────────┬────────────────────────┘
                 │
         ┌───────┴───────┐
         ▼               ▼
┌────────────────┐ ┌────────────────┐
│  OpenCV        │ │  Open3D        │
│  (Computer     │ │  (3D           │
│   Vision)      │ │   Processing)  │
└────────────────┘ └────────────────┘
```

### Component Breakdown

#### UI Layer (`src/ui/`)
- **MainWindow**: Primary application window
- **ReconstructionWorker**: Background thread for processing
- Handles user interactions and display

#### Core Layer (`src/core/`)
- **ReconstructionEngine**: Main 3D reconstruction logic
- Feature detection and matching
- 3D triangulation and point cloud generation

#### Utilities (`src/utils/`)
- **Logger**: Logging configuration
- **Helpers**: Common utility functions

## Code Structure

### Directory Layout

```
src/
├── __init__.py              # Package initialization
├── main.py                  # Application entry point
├── core/
│   ├── __init__.py
│   └── reconstruction_engine.py  # Core reconstruction logic
├── ui/
│   ├── __init__.py
│   └── main_window.py       # Main UI window
└── utils/
    ├── __init__.py
    ├── logger.py            # Logging utilities
    └── helpers.py           # Helper functions
```

### Key Classes

#### ReconstructionEngine

**Purpose**: Performs 3D reconstruction from images

**Key Methods**:
```python
class ReconstructionEngine:
    def load_images(image_paths: List[str]) -> bool
    def detect_features(progress_callback) -> bool
    def match_features(progress_callback) -> bool
    def reconstruct_3d(progress_callback) -> bool
    def export_point_cloud(filepath: str, format: str) -> bool
    def get_point_cloud() -> o3d.geometry.PointCloud
```

**Workflow**:
1. Load images from file paths
2. Detect SIFT features in each image
3. Match features between consecutive pairs
4. Estimate camera matrices
5. Triangulate 3D points
6. Filter outliers
7. Create point cloud with colors

#### MainWindow

**Purpose**: Main application GUI

**Key Components**:
```python
class MainWindow(QMainWindow):
    def __init__(engine: ReconstructionEngine)
    def load_images()
    def start_reconstruction()
    def export_model()
    def open_3d_viewer()
```

**UI Elements**:
- Image selection panel
- Reconstruction controls
- Progress tracking
- Statistics display
- Log viewer

#### ReconstructionWorker

**Purpose**: Background thread for long-running operations

**Key Features**:
- Prevents UI freezing
- Emits progress signals
- Handles errors gracefully

```python
class ReconstructionWorker(QThread):
    progress = pyqtSignal(int)
    status = pyqtSignal(str)
    finished = pyqtSignal(bool, str)

    def run()
```

## Building and Deployment

### Development Build

```bash
# Run directly with Python
python src/main.py
```

### Production Build

#### Windows Executable

```bash
# Using build script
build\build_windows.bat

# Or manually
pyinstaller build/3DReconstruction.spec --clean
```

Output: `dist/3DReconstructionStudio/3DReconstructionStudio.exe`

#### Windows Installer

Prerequisites: [Inno Setup](https://jrsoftware.org/isinfo.php)

```bash
# 1. Build executable first
build\build_windows.bat

# 2. Compile installer
# Open installer/setup_script.iss in Inno Setup
# Click "Compile"
```

Output: `dist/installer/3DReconstructionStudio_Setup_v1.0.0.exe`

### Build Configuration

#### PyInstaller Spec File

Key settings in `build/3DReconstruction.spec`:

```python
# Hidden imports (add if needed)
hiddenimports = [
    'PyQt6.QtCore',
    'cv2',
    'open3d',
    # ...
]

# Data files to include
datas = [
    ('resources', 'resources'),
    ('examples', 'examples'),
]

# Executable configuration
exe = EXE(
    console=False,  # GUI app (no console)
    icon='resources/icons/app_icon.ico',
    # ...
)
```

## Testing

### Unit Tests

Create tests in `tests/` directory:

```python
# tests/test_reconstruction.py
import pytest
from src.core.reconstruction_engine import ReconstructionEngine

def test_engine_initialization():
    engine = ReconstructionEngine()
    assert engine is not None
    assert engine.detector is not None

def test_load_images():
    engine = ReconstructionEngine()
    # Test implementation
```

### Running Tests

```bash
# Run all tests
pytest tests/

# Run with coverage
pytest --cov=src tests/

# Run specific test file
pytest tests/test_reconstruction.py
```

### Manual Testing Checklist

- [ ] Application launches without errors
- [ ] Can load images successfully
- [ ] Reconstruction completes for 2+ images
- [ ] Progress bar updates correctly
- [ ] Statistics are displayed
- [ ] 3D viewer opens and displays model
- [ ] Can export to PLY format
- [ ] Can export to OBJ format
- [ ] Can export to STL format
- [ ] Log messages are clear and helpful
- [ ] Error handling works correctly
- [ ] Application closes cleanly

## Code Style and Standards

### Python Style Guide

Follow PEP 8 with these specifics:

```python
# Use type hints
def process_image(image_path: str) -> bool:
    pass

# Document functions
def complex_function(param1: int, param2: str) -> dict:
    """
    Brief description of function.

    Args:
        param1: Description of param1
        param2: Description of param2

    Returns:
        Dictionary containing results
    """
    pass

# Use meaningful names
image_paths = []  # Good
ip = []  # Bad

# Constants in UPPERCASE
MAX_IMAGES = 100
DEFAULT_FEATURES = 2000
```

### Code Formatting

```bash
# Format code with Black
black src/

# Check linting
pylint src/

# Type checking
mypy src/
```

### Documentation

- Document all public classes and methods
- Use docstrings (Google style)
- Keep README updated
- Update CHANGELOG for releases

## Contributing

### Contribution Workflow

1. **Fork Repository**
   ```bash
   # Fork on GitHub, then clone
   git clone https://github.com/yourusername/3d-reconstruction-from-images.git
   ```

2. **Create Feature Branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

3. **Make Changes**
   - Write code
   - Add tests
   - Update documentation

4. **Test Changes**
   ```bash
   pytest tests/
   black src/
   pylint src/
   ```

5. **Commit Changes**
   ```bash
   git add .
   git commit -m "Add: Brief description of changes"
   ```

6. **Push and Create PR**
   ```bash
   git push origin feature/your-feature-name
   # Create Pull Request on GitHub
   ```

### Commit Message Format

```
Type: Brief description (50 chars or less)

More detailed explanation if needed (wrap at 72 chars).
Include motivation for change and contrast with previous behavior.

- Bullet points are okay
- Use present tense: "Add feature" not "Added feature"
- Reference issues: "Fixes #123"
```

**Types**:
- `Add`: New feature
- `Fix`: Bug fix
- `Update`: Enhancement to existing feature
- `Refactor`: Code restructuring
- `Docs`: Documentation changes
- `Test`: Test additions/changes
- `Build`: Build system changes

### Pull Request Guidelines

- Describe what the PR does
- Reference related issues
- Include screenshots for UI changes
- Ensure all tests pass
- Update documentation
- Keep PRs focused (one feature/fix per PR)

## Advanced Topics

### Adding New Features

#### Example: Add New Export Format

1. **Update ReconstructionEngine**
   ```python
   def export_point_cloud(self, filepath: str, format: str) -> bool:
       # Add new format handling
       if format.lower() == 'xyz':
           return self._export_xyz(filepath)
   ```

2. **Update UI**
   ```python
   # In main_window.py
   self.format_combo.addItems(['PLY', 'OBJ', 'STL', 'XYZ'])
   ```

3. **Test Implementation**
   ```python
   # In tests/
   def test_xyz_export():
       # Test new export format
   ```

### Performance Optimization

#### Profiling
```python
import cProfile
import pstats

profiler = cProfile.Profile()
profiler.enable()
# Code to profile
profiler.disable()

stats = pstats.Stats(profiler)
stats.sort_stats('cumulative')
stats.print_stats(10)
```

#### Common Optimizations
- Use NumPy vectorization
- Implement caching for repeated operations
- Optimize image loading (resize if needed)
- Use multiprocessing for independent tasks

### Debugging Tips

```python
# Enable verbose logging
logger.setLevel(logging.DEBUG)

# Add breakpoints in code
import pdb; pdb.set_trace()

# PyQt debugging
import sys
sys.excepthook = lambda *args: pdb.set_trace()
```

## Release Process

### Version Numbering

Use Semantic Versioning (MAJOR.MINOR.PATCH):
- MAJOR: Breaking changes
- MINOR: New features (backward compatible)
- PATCH: Bug fixes

### Release Checklist

- [ ] Update version in `src/__init__.py`
- [ ] Update version in spec file
- [ ] Update CHANGELOG.md
- [ ] Run full test suite
- [ ] Build executable
- [ ] Test executable on clean Windows install
- [ ] Create installer
- [ ] Test installer
- [ ] Tag release in Git
- [ ] Create GitHub release
- [ ] Upload binaries

---

**Questions?** Open an issue on GitHub!
