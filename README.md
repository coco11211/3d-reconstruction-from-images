# 3D Reconstruction Studio

<p align="center">
  <strong>Professional 3D Reconstruction Application for Windows 11</strong>
</p>

<p align="center">
  Transform your 2D images into stunning 3D models using advanced Structure from Motion (SfM) technology
</p>

---

## Features

- **Multi-Image 3D Reconstruction**: Create 3D point clouds and meshes from multiple 2D images
- **Advanced Computer Vision**: Powered by OpenCV and Open3D libraries
- **Modern Windows 11 UI**: Beautiful, intuitive interface designed for Windows 11
- **Real-time Progress Tracking**: Monitor reconstruction progress with detailed statistics
- **Multiple Export Formats**: Export to PLY, OBJ, and STL formats
- **Interactive 3D Viewer**: Visualize your reconstructed models in real-time
- **Production Ready**: Built with professional error handling and logging

## Screenshots

### Main Application Window
The application features a modern, Windows 11-styled interface with intuitive controls for image loading, reconstruction, and export.

### 3D Viewer
Interactive 3D visualization allows you to explore your reconstructed point clouds and meshes.

## System Requirements

### Minimum Requirements
- **Operating System**: Windows 10 (1809) or Windows 11
- **Processor**: Intel Core i5 or AMD Ryzen 5 (4 cores)
- **RAM**: 8 GB
- **Graphics**: OpenGL 3.3+ compatible GPU
- **Storage**: 2 GB free space

### Recommended Requirements
- **Operating System**: Windows 11
- **Processor**: Intel Core i7 or AMD Ryzen 7 (8 cores)
- **RAM**: 16 GB or more
- **Graphics**: Dedicated GPU with 4GB VRAM
- **Storage**: 10 GB free space (for projects)

## Installation

### Option 1: Windows Installer (Recommended)

1. Download the latest installer: `3DReconstructionStudio_Setup_v1.0.0.exe`
2. Run the installer and follow the on-screen instructions
3. Launch the application from the Start Menu or Desktop shortcut

### Option 2: Portable Executable

1. Download and extract `3DReconstructionStudio_Portable.zip`
2. Navigate to the extracted folder
3. Run `3DReconstructionStudio.exe`

### Option 3: Build from Source

```bash
# Clone the repository
git clone https://github.com/yourusername/3d-reconstruction-from-images.git
cd 3d-reconstruction-from-images

# Install dependencies
pip install -r requirements.txt

# Run the application
python src/main.py
```

## Quick Start Guide

### 1. Load Images
- Click **"Load Images"** button or use **File → Load Images** (Ctrl+O)
- Select at least 2 images (preferably 5-20 for best results)
- Supported formats: JPG, PNG, BMP, TIFF

### 2. Start Reconstruction
- Click **"Start Reconstruction"** button
- Wait for the process to complete (progress bar shows status)
- The application will:
  - Detect features in all images
  - Match features between image pairs
  - Perform triangulation and create 3D point cloud

### 3. View Results
- Click **"View 3D Model"** to open interactive viewer
- Use mouse to rotate, zoom, and pan
- Statistics panel shows reconstruction details

### 4. Export Model
- Select export format: PLY (Point Cloud), OBJ (Mesh), or STL (Mesh)
- Click **"Export Model"** button or use **File → Export** (Ctrl+E)
- Choose save location and filename

## Best Practices for Image Capture

For optimal 3D reconstruction results:

### Image Quality
- Use high-resolution images (at least 1920x1080)
- Ensure good lighting conditions
- Avoid motion blur

### Camera Movement
- Move camera around the object (not the object around camera)
- Maintain 60-80% overlap between consecutive images
- Keep consistent distance from object
- Capture from multiple angles and heights

### Scene Characteristics
- Objects with textured surfaces work best
- Avoid reflective or transparent surfaces
- Ensure sufficient lighting without harsh shadows
- Static scenes (no moving objects)

### Image Count
- Minimum: 2 images (basic reconstruction)
- Recommended: 10-30 images (good quality)
- Maximum: 100 images (high detail, longer processing)

## Technical Details

### Technologies Used

- **Python 3.10+**: Core programming language
- **PyQt6**: Modern GUI framework
- **OpenCV**: Computer vision and feature detection
- **Open3D**: 3D data processing and visualization
- **NumPy & SciPy**: Numerical computations
- **VTK**: Advanced 3D graphics

### Reconstruction Pipeline

1. **Feature Detection**: SIFT algorithm detects distinctive keypoints
2. **Feature Matching**: Brute-force matcher with Lowe's ratio test
3. **Camera Pose Estimation**: Essential matrix and pose recovery
4. **Triangulation**: Convert 2D matches to 3D points
5. **Outlier Removal**: Statistical filtering for clean point cloud
6. **Mesh Generation**: Poisson surface reconstruction (optional)

## Project Structure

```
3d-reconstruction-from-images/
├── src/
│   ├── core/                  # Core reconstruction engine
│   │   └── reconstruction_engine.py
│   ├── ui/                    # User interface
│   │   └── main_window.py
│   ├── utils/                 # Utilities and helpers
│   │   ├── logger.py
│   │   └── helpers.py
│   └── main.py               # Application entry point
├── build/                     # Build scripts and configurations
│   ├── 3DReconstruction.spec # PyInstaller spec
│   ├── build_windows.bat     # Windows build script
│   └── build_windows.ps1     # PowerShell build script
├── installer/                 # Installer configuration
│   └── setup_script.iss      # Inno Setup script
├── docs/                      # Documentation
│   ├── USER_GUIDE.md
│   ├── DEVELOPER_GUIDE.md
│   └── API_REFERENCE.md
├── resources/                 # Application resources
│   ├── icons/
│   └── samples/
├── examples/                  # Example images
├── tests/                     # Unit tests
├── requirements.txt          # Python dependencies
└── README.md                 # This file
```

## Building from Source

### Prerequisites
- Python 3.10 or later
- pip package manager
- PyInstaller (for building executable)
- Inno Setup (for creating installer)

### Build Steps

#### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

#### 2. Build Executable (Windows)
```bash
# Using batch script
build\build_windows.bat

# Or using PowerShell
.\build\build_windows.ps1

# Or manually with PyInstaller
pyinstaller build/3DReconstruction.spec --clean
```

#### 3. Create Installer (Optional)
1. Install [Inno Setup](https://jrsoftware.org/isinfo.php)
2. Open `installer/setup_script.iss` in Inno Setup
3. Click "Compile" to create installer
4. Installer will be in `dist/installer/`

## Troubleshooting

### Common Issues

**Issue**: Application won't start
- **Solution**: Ensure all dependencies are installed: `pip install -r requirements.txt`
- Check log files in `logs/` directory

**Issue**: Reconstruction fails with few points
- **Solution**:
  - Use more images (at least 5-10)
  - Ensure images have sufficient overlap
  - Check that images have clear, textured features

**Issue**: Out of memory error
- **Solution**:
  - Reduce number of images
  - Use lower resolution images
  - Close other applications

**Issue**: Export fails
- **Solution**:
  - Check disk space
  - Ensure write permissions for export location
  - Try different export format

### Getting Help

- Check the [User Guide](docs/USER_GUIDE.md)
- Review the [Developer Guide](docs/DEVELOPER_GUIDE.md)
- Open an issue on GitHub
- Check application logs in `logs/` directory

## Development

### Running Tests
```bash
pytest tests/
```

### Code Style
This project follows PEP 8 guidelines. Format code with:
```bash
black src/
```

### Contributing
Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- OpenCV team for computer vision library
- Open3D team for 3D processing library
- PyQt team for GUI framework
- All contributors and testers

## Version History

### Version 1.0.0 (2024)
- Initial release
- Multi-image 3D reconstruction
- Windows 11 optimized interface
- PLY, OBJ, STL export support
- Interactive 3D viewer
- Production-ready build system

---

<p align="center">
  Made with ❤️ for the 3D reconstruction community
</p>
