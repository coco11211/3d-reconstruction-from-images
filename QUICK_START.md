# Quick Start Guide

Get started with 3D Reconstruction Studio in minutes!

## Installation

### Option 1: Using Installer (Easiest)
1. Download `3DReconstructionStudio_Setup_v1.0.0.exe`
2. Run installer
3. Launch from Start Menu

### Option 2: From Source
```bash
# 1. Clone repository
git clone https://github.com/yourusername/3d-reconstruction-from-images.git
cd 3d-reconstruction-from-images

# 2. Run installation script
install_dependencies.bat

# 3. Run application
run_app.bat
```

## First Reconstruction (5 Minutes)

### Step 1: Take Photos (2 minutes)
- Choose a textured object (coffee mug, toy, small statue)
- Take 10-15 photos from different angles
- Ensure 60-80% overlap between photos
- Use good lighting

### Step 2: Load Images (30 seconds)
1. Launch application
2. Click **"Load Images"** button
3. Select your photos
4. Click **"Open"**

### Step 3: Reconstruct (2 minutes)
1. Click **"Start Reconstruction"**
2. Wait for processing to complete
3. Watch progress bar

### Step 4: View & Export (30 seconds)
1. Click **"View 3D Model"** to see result
2. Select export format (PLY/OBJ/STL)
3. Click **"Export Model"**
4. Save your 3D model

## Tips for Best Results

### Camera Tips
- ✅ Move camera around object (not object around camera)
- ✅ Keep consistent distance
- ✅ Ensure good overlap between photos
- ✅ Use manual focus (disable autofocus)

### Scene Tips
- ✅ Textured surfaces (patterns, colors)
- ✅ Matte finish objects
- ✅ Good, even lighting
- ❌ Reflective surfaces
- ❌ Transparent objects
- ❌ Moving objects

### Photo Count
- **5-10 photos**: Quick test
- **10-20 photos**: Good quality
- **20-50 photos**: High quality
- **50+ photos**: Maximum detail (slower)

## Troubleshooting

**Problem**: Reconstruction fails
- Solution: Ensure at least 2 images, check image quality

**Problem**: Few points generated
- Solution: Add more images, improve overlap

**Problem**: Application slow
- Solution: Use fewer/smaller images

## Learn More

- [Full User Guide](docs/USER_GUIDE.md)
- [Developer Guide](docs/DEVELOPER_GUIDE.md)
- [README](README.md)

## Support

- GitHub Issues: Report bugs
- Logs: Check `logs/` directory

---

**Ready to create amazing 3D models! 🚀**
