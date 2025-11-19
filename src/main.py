"""
3D Reconstruction Studio - Main Application Entry Point
Production-ready Windows 11 Application
"""

import sys
import logging
from pathlib import Path

from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPalette, QColor

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.core.reconstruction_engine import ReconstructionEngine
from src.ui.main_window import MainWindow
from src.utils.logger import setup_logger, get_log_filename
from src.utils.helpers import get_app_name


def setup_application_style(app: QApplication):
    """Set up application-wide styling for Windows 11"""
    # Enable high DPI scaling
    app.setStyle("Fusion")

    # Set application palette for better Windows 11 look
    palette = QPalette()
    palette.setColor(QPalette.ColorRole.Window, QColor(243, 243, 243))
    palette.setColor(QPalette.ColorRole.WindowText, QColor(31, 31, 31))
    palette.setColor(QPalette.ColorRole.Base, QColor(255, 255, 255))
    palette.setColor(QPalette.ColorRole.AlternateBase, QColor(248, 248, 248))
    palette.setColor(QPalette.ColorRole.ToolTipBase, QColor(255, 255, 255))
    palette.setColor(QPalette.ColorRole.ToolTipText, QColor(31, 31, 31))
    palette.setColor(QPalette.ColorRole.Text, QColor(31, 31, 31))
    palette.setColor(QPalette.ColorRole.Button, QColor(255, 255, 255))
    palette.setColor(QPalette.ColorRole.ButtonText, QColor(31, 31, 31))
    palette.setColor(QPalette.ColorRole.Link, QColor(0, 120, 212))
    palette.setColor(QPalette.ColorRole.Highlight, QColor(0, 120, 212))
    palette.setColor(QPalette.ColorRole.HighlightedText, QColor(255, 255, 255))

    app.setPalette(palette)


def main():
    """Main application entry point"""
    # Set up logging
    log_file = get_log_filename()
    logger = setup_logger("3DReconstruction", log_file)
    logger.info("=" * 60)
    logger.info("3D Reconstruction Studio - Starting Application")
    logger.info("=" * 60)
    logger.info(f"Log file: {log_file}")

    # Enable high DPI support
    QApplication.setHighDpiScaleFactorRoundingPolicy(
        Qt.HighDpiScaleFactorRoundingPolicy.PassThrough
    )

    # Create application
    app = QApplication(sys.argv)
    app.setApplicationName(get_app_name())
    app.setApplicationDisplayName(get_app_name())

    # Set up styling
    setup_application_style(app)

    # Create reconstruction engine
    logger.info("Initializing reconstruction engine...")
    engine = ReconstructionEngine()

    # Create and show main window
    logger.info("Creating main window...")
    window = MainWindow(engine)
    window.show()

    logger.info("Application ready")

    # Run application
    exit_code = app.exec()

    logger.info("Application exiting")
    return exit_code


if __name__ == "__main__":
    sys.exit(main())
