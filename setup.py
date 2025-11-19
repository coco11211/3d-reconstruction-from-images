"""
Setup script for 3D Reconstruction Studio
"""

from setuptools import setup, find_packages
from pathlib import Path

# Read README for long description
readme_file = Path(__file__).parent / "README.md"
long_description = readme_file.read_text(encoding="utf-8") if readme_file.exists() else ""

# Read requirements
requirements_file = Path(__file__).parent / "requirements.txt"
requirements = []
if requirements_file.exists():
    requirements = [
        line.strip()
        for line in requirements_file.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.startswith("#")
    ]

setup(
    name="3d-reconstruction-studio",
    version="1.0.0",
    author="3D Reconstruction Team",
    author_email="contact@example.com",
    description="Professional 3D reconstruction application for Windows 11",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/3d-reconstruction-from-images",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: End Users/Desktop",
        "Intended Audience :: Science/Research",
        "Topic :: Multimedia :: Graphics :: 3D Modeling",
        "Topic :: Scientific/Engineering :: Image Recognition",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Operating System :: Microsoft :: Windows :: Windows 10",
        "Operating System :: Microsoft :: Windows :: Windows 11",
    ],
    python_requires=">=3.10",
    install_requires=requirements,
    extras_require={
        "dev": [
            "pytest>=7.0",
            "black>=23.0",
            "pylint>=2.15",
            "mypy>=1.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "3d-reconstruction=src.main:main",
        ],
    },
    include_package_data=True,
    package_data={
        "": ["resources/*", "examples/*"],
    },
    keywords="3d reconstruction photogrammetry structure-from-motion computer-vision",
    project_urls={
        "Bug Reports": "https://github.com/yourusername/3d-reconstruction-from-images/issues",
        "Source": "https://github.com/yourusername/3d-reconstruction-from-images",
        "Documentation": "https://github.com/yourusername/3d-reconstruction-from-images/tree/main/docs",
    },
)
