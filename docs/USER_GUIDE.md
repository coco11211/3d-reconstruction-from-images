# 3D Reconstruction Studio - User Guide

## Table of Contents
1. [Getting Started](#getting-started)
2. [User Interface Overview](#user-interface-overview)
3. [Step-by-Step Tutorial](#step-by-step-tutorial)
4. [Advanced Features](#advanced-features)
5. [Tips and Best Practices](#tips-and-best-practices)
6. [Troubleshooting](#troubleshooting)

## Getting Started

### First Launch
When you first launch 3D Reconstruction Studio, you'll see the main window with:
- **Left Panel**: Controls for loading images and starting reconstruction
- **Right Panel**: Statistics and processing logs
- **Menu Bar**: File, View, and Help menus
- **Status Bar**: Current application status

### Understanding the Interface

The application is divided into three main sections:

1. **Image Selection** (Top Left)
   - Load your source images
   - View list of loaded images
   - Clear images when needed

2. **3D Reconstruction** (Middle Left)
   - Start the reconstruction process
   - Monitor progress with real-time updates
   - View current processing status

3. **Export Options** (Bottom Left)
   - Choose export format
   - Export your 3D model
   - Open interactive 3D viewer

## User Interface Overview

### Main Window Components

#### Image Selection Group
- **Load Images Button**: Opens file dialog to select images
  - Keyboard shortcut: Ctrl+O
  - Supports multiple file selection
  - Accepted formats: JPG, PNG, BMP, TIFF

- **Image List**: Shows all loaded images
  - Displays filename for each image
  - Auto-updates when images are added/removed

- **Clear All Button**: Removes all loaded images
  - Useful for starting fresh
  - Requires confirmation

#### Reconstruction Group
- **Start Reconstruction Button**: Begins the 3D reconstruction process
  - Only enabled when 2+ images are loaded
  - Becomes disabled during processing
  - Shows clear visual feedback

- **Progress Bar**: Shows reconstruction progress
  - Ranges from 0-100%
  - Updates in real-time
  - Different stages shown

- **Status Label**: Current processing stage
  - "Loading images..."
  - "Detecting features..."
  - "Matching features..."
  - "Reconstructing 3D model..."

#### Export Options Group
- **Format Selector**: Choose export format
  - PLY: Point cloud format (recommended for raw data)
  - OBJ: Mesh format (good for 3D software)
  - STL: Mesh format (good for 3D printing)

- **Export Model Button**: Save your 3D model
  - Only enabled after successful reconstruction
  - Keyboard shortcut: Ctrl+E
  - Opens save file dialog

- **View 3D Model Button**: Open interactive viewer
  - Only enabled after reconstruction
  - Opens in new window
  - Allows rotation, zoom, pan

#### Statistics Panel (Right Side)
- **Images**: Number of loaded images
- **Features**: Average features detected per image
- **Matches**: Average matches found between image pairs
- **3D Points**: Total points in reconstructed model

#### Processing Log (Right Side)
- Real-time log of all operations
- Color-coded messages
- Scrollable history
- Can be cleared with "Clear Log" button

## Step-by-Step Tutorial

### Tutorial 1: Basic 3D Reconstruction

#### Step 1: Prepare Your Images
1. Choose an object or scene to reconstruct
2. Take 10-20 photos from different angles
3. Ensure photos overlap by about 60-80%
4. Use good lighting
5. Keep the object/scene static

#### Step 2: Load Images
1. Click **"Load Images"** button
2. Navigate to your image folder
3. Select all images (Ctrl+A to select all)
4. Click **"Open"**
5. Verify images appear in the list

#### Step 3: Start Reconstruction
1. Click **"Start Reconstruction"** button
2. Wait for process to complete (may take 1-5 minutes)
3. Watch the progress bar and status messages
4. Check the log for detailed information

#### Step 4: View Results
1. Once complete, statistics will update
2. Click **"View 3D Model"** to see your reconstruction
3. In the viewer:
   - **Left-click + drag**: Rotate model
   - **Right-click + drag**: Pan/move
   - **Scroll wheel**: Zoom in/out
   - **Middle-click + drag**: Pan

#### Step 5: Export Your Model
1. Select desired format from dropdown
   - Choose PLY for point cloud
   - Choose OBJ or STL for mesh
2. Click **"Export Model"**
3. Choose save location
4. Enter filename
5. Click **"Save"**

### Tutorial 2: High-Quality Reconstruction

For professional results with maximum detail:

#### Image Capture
1. Use a DSLR or high-quality smartphone camera
2. Take 30-50 images
3. Use manual focus (disable autofocus)
4. Use consistent lighting
5. Take images in a systematic pattern:
   - Circle around object at one height
   - Move up or down slightly
   - Circle again
   - Repeat for 3-5 height levels

#### Processing
1. Load all images
2. Note the image count in statistics
3. Start reconstruction
4. Processing may take 5-15 minutes
5. Higher image count = more detail + longer processing

#### Quality Check
1. View the 3D model
2. Check for gaps or holes
3. Verify details are captured
4. If quality is poor:
   - Add more images
   - Improve image overlap
   - Check lighting consistency

## Advanced Features

### Menu Bar Features

#### File Menu
- **Load Images (Ctrl+O)**: Quick access to image loading
- **Export Point Cloud (Ctrl+E)**: Quick export
- **Exit (Ctrl+Q)**: Close application

#### View Menu
- **3D Viewer**: Opens interactive 3D visualization window

#### Help Menu
- **About**: Application information and version

### Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| Ctrl+O | Load Images |
| Ctrl+E | Export Model |
| Ctrl+Q | Exit Application |

### Export Format Details

#### PLY Format (Point Cloud)
- **Best for**: Raw reconstruction data, point cloud viewers
- **Pros**: Preserves all points, includes color, widely supported
- **Cons**: Not suitable for 3D printing
- **Recommended for**: Scientific visualization, analysis

#### OBJ Format (Mesh)
- **Best for**: 3D modeling software (Blender, Maya, 3ds Max)
- **Pros**: Industry standard, supports textures, editable
- **Cons**: Larger file size
- **Recommended for**: Further editing, animation, rendering

#### STL Format (Mesh)
- **Best for**: 3D printing
- **Pros**: Optimized for manufacturing, universal support
- **Cons**: No color information
- **Recommended for**: 3D printing, CAD applications

### Understanding Statistics

#### Images Count
- Shows total images loaded
- Minimum: 2 (basic reconstruction)
- Recommended: 10-30 (good quality)
- Maximum: 100 (very detailed)

#### Features Detected
- Shows average keypoints per image
- Typical range: 500-2000 per image
- Higher = better matching potential
- Low count may indicate:
  - Poor image quality
  - Lack of texture
  - Blurry images

#### Matches Found
- Shows average matches between image pairs
- Typical range: 100-500 per pair
- Higher = better reconstruction
- Low count may indicate:
  - Insufficient image overlap
  - Different viewing angles too extreme
  - Moving objects in scene

#### 3D Points
- Total points in final reconstruction
- Typical range: 5,000-100,000 points
- More points = more detail
- After outlier removal, some points are discarded

## Tips and Best Practices

### Image Capture Tips

1. **Overlap is Key**
   - Ensure 60-80% overlap between consecutive images
   - Each point should be visible in at least 3 images

2. **Lighting**
   - Use consistent, diffuse lighting
   - Avoid harsh shadows
   - Outdoor: Overcast days are ideal
   - Indoor: Use multiple soft light sources

3. **Camera Settings**
   - Use manual focus
   - Fix exposure settings
   - Disable flash
   - Use lowest ISO possible
   - Use tripod if possible

4. **Movement Pattern**
   - Move in systematic patterns
   - Keep consistent distance
   - Don't move too fast between shots
   - Cover all angles

### Reconstruction Tips

1. **Start Small**
   - Test with 5-10 images first
   - Verify quality before processing all images
   - Adjust capture technique if needed

2. **Monitor Progress**
   - Watch the log messages
   - Check for warnings
   - Note feature detection counts

3. **Quality vs. Speed**
   - Fewer images = faster processing
   - More images = better quality
   - Find the balance for your needs

### Export Tips

1. **Choose Right Format**
   - PLY for viewing and analysis
   - OBJ for editing and rendering
   - STL for 3D printing

2. **File Naming**
   - Use descriptive names
   - Include date/version
   - Example: "vase_v1_20240115.ply"

3. **Backup**
   - Keep original images
   - Save multiple export formats
   - Document reconstruction settings

## Troubleshooting

### Problem: Reconstruction Fails

**Symptom**: Error message appears, no 3D model created

**Solutions**:
1. Check that you have at least 2 images loaded
2. Verify images are valid (not corrupted)
3. Ensure images show the same object/scene
4. Try with fewer images first
5. Check log for specific error messages

### Problem: Very Few Points Generated

**Symptom**: Reconstruction completes but only generates 100-1000 points

**Solutions**:
1. Add more images
2. Improve image overlap
3. Use images with more texture/features
4. Avoid reflective surfaces
5. Ensure images are in focus

### Problem: Application Runs Slowly

**Symptom**: Progress bar moves very slowly

**Solutions**:
1. Close other applications
2. Reduce number of images
3. Use lower resolution images (resize before loading)
4. Free up RAM
5. Be patient - complex scenes take time

### Problem: Export Fails

**Symptom**: Error when trying to export model

**Solutions**:
1. Check disk space
2. Verify write permissions
3. Try different export location
4. Use shorter file path
5. Try different export format

### Problem: Can't See Model in Viewer

**Symptom**: 3D viewer opens but shows black screen

**Solutions**:
1. Check that GPU drivers are updated
2. Verify OpenGL support
3. Try zooming out (scroll wheel)
4. Model might be very small/large - adjust zoom
5. Check that reconstruction actually completed

### Problem: Out of Memory Error

**Symptom**: Application crashes or shows memory error

**Solutions**:
1. Reduce number of images
2. Use lower resolution images
3. Close other applications
4. Increase virtual memory (Windows settings)
5. Upgrade RAM if possible

## Getting More Help

### Log Files
- Check `logs/` directory for detailed error messages
- Each session creates a new log file
- Include logs when reporting issues

### Application Information
- View → About: Shows version information
- Help → About: Contact information

### Community Support
- GitHub Issues: Report bugs and request features
- Documentation: Check other guides in `docs/` folder

---

**Happy Reconstructing!**
