"""
Helper utilities for the application
"""

from pathlib import Path
from typing import List
import sys


def get_supported_image_formats() -> List[str]:
    """Get list of supported image file extensions"""
    return ['.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.tif']


def is_image_file(filepath: str) -> bool:
    """Check if file is a supported image format"""
    return Path(filepath).suffix.lower() in get_supported_image_formats()


def filter_image_files(filepaths: List[str]) -> List[str]:
    """Filter list to only include valid image files"""
    return [fp for fp in filepaths if is_image_file(fp)]


def get_app_version() -> str:
    """Get application version"""
    return "1.0.0"


def get_app_name() -> str:
    """Get application name"""
    return "3D Reconstruction Studio"


def format_file_size(size_bytes: int) -> str:
    """Format file size in human-readable format"""
    for unit in ['B', 'KB', 'MB', 'GB']:
        if size_bytes < 1024.0:
            return f"{size_bytes:.1f} {unit}"
        size_bytes /= 1024.0
    return f"{size_bytes:.1f} TB"


def get_resource_path(relative_path: str) -> Path:
    """Get absolute path to resource, works for dev and PyInstaller"""
    try:
        # PyInstaller creates a temp folder and stores path in _MEIPASS
        base_path = Path(sys._MEIPASS)
    except AttributeError:
        base_path = Path(__file__).parent.parent.parent

    return base_path / relative_path


def validate_images_for_reconstruction(image_paths: List[str]) -> tuple[bool, str]:
    """
    Validate that images are suitable for reconstruction

    Returns:
        (is_valid, error_message)
    """
    if len(image_paths) < 2:
        return False, "At least 2 images are required for 3D reconstruction"

    if len(image_paths) > 100:
        return False, "Maximum 100 images supported in this version"

    # Check all files exist and are images
    for path in image_paths:
        if not Path(path).exists():
            return False, f"File not found: {path}"

        if not is_image_file(path):
            return False, f"Unsupported file format: {path}"

    return True, ""
