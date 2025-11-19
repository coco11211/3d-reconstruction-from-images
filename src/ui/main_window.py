"""
Main Window for 3D Reconstruction Application
Modern Windows 11 styled interface using PyQt6
"""

from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QPushButton,
    QLabel, QListWidget, QProgressBar, QTextEdit, QSplitter,
    QFileDialog, QMessageBox, QGroupBox, QGridLayout, QComboBox,
    QStatusBar, QMenuBar, QMenu
)
from PyQt6.QtCore import Qt, QThread, pyqtSignal, QSize
from PyQt6.QtGui import QAction, QIcon, QFont, QPalette, QColor
from pathlib import Path
from typing import List
import logging


class ReconstructionWorker(QThread):
    """Worker thread for 3D reconstruction to keep UI responsive"""

    progress = pyqtSignal(int)
    status = pyqtSignal(str)
    finished = pyqtSignal(bool, str)

    def __init__(self, engine, image_paths):
        super().__init__()
        self.engine = engine
        self.image_paths = image_paths

    def run(self):
        """Run the reconstruction pipeline"""
        try:
            # Load images
            self.status.emit("Loading images...")
            if not self.engine.load_images(self.image_paths):
                self.finished.emit(False, "Failed to load images")
                return

            self.progress.emit(20)

            # Detect features
            self.status.emit("Detecting features...")
            if not self.engine.detect_features(lambda p: self.progress.emit(20 + int(p * 0.3))):
                self.finished.emit(False, "Failed to detect features")
                return

            self.progress.emit(50)

            # Match features
            self.status.emit("Matching features...")
            if not self.engine.match_features(lambda p: self.progress.emit(50 + int(p * 0.2))):
                self.finished.emit(False, "Failed to match features")
                return

            self.progress.emit(70)

            # Reconstruct 3D
            self.status.emit("Reconstructing 3D model...")
            if not self.engine.reconstruct_3d(lambda p: self.progress.emit(70 + int(p * 0.3))):
                self.finished.emit(False, "Failed to reconstruct 3D model")
                return

            self.progress.emit(100)
            self.status.emit("Reconstruction complete!")
            self.finished.emit(True, "3D reconstruction completed successfully")

        except Exception as e:
            self.finished.emit(False, f"Error: {str(e)}")


class MainWindow(QMainWindow):
    """Main application window"""

    def __init__(self, engine):
        super().__init__()
        self.engine = engine
        self.logger = logging.getLogger(__name__)
        self.image_paths = []
        self.worker = None

        self.init_ui()
        self.apply_windows11_style()

    def init_ui(self):
        """Initialize the user interface"""
        self.setWindowTitle("3D Reconstruction Studio - Windows 11")
        self.setGeometry(100, 100, 1400, 900)

        # Create menu bar
        self.create_menu_bar()

        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # Main layout
        main_layout = QHBoxLayout(central_widget)

        # Left panel - Controls
        left_panel = self.create_left_panel()
        main_layout.addWidget(left_panel, 1)

        # Right panel - Visualization and logs
        right_panel = self.create_right_panel()
        main_layout.addWidget(right_panel, 2)

        # Status bar
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        self.status_bar.showMessage("Ready")

    def create_menu_bar(self):
        """Create application menu bar"""
        menubar = self.menuBar()

        # File menu
        file_menu = menubar.addMenu("&File")

        load_action = QAction("&Load Images", self)
        load_action.setShortcut("Ctrl+O")
        load_action.triggered.connect(self.load_images)
        file_menu.addAction(load_action)

        export_action = QAction("&Export Point Cloud", self)
        export_action.setShortcut("Ctrl+E")
        export_action.triggered.connect(self.export_model)
        file_menu.addAction(export_action)

        file_menu.addSeparator()

        exit_action = QAction("E&xit", self)
        exit_action.setShortcut("Ctrl+Q")
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)

        # View menu
        view_menu = menubar.addMenu("&View")

        view_3d_action = QAction("&3D Viewer", self)
        view_3d_action.triggered.connect(self.open_3d_viewer)
        view_menu.addAction(view_3d_action)

        # Help menu
        help_menu = menubar.addMenu("&Help")

        about_action = QAction("&About", self)
        about_action.triggered.connect(self.show_about)
        help_menu.addAction(about_action)

    def create_left_panel(self) -> QWidget:
        """Create left control panel"""
        panel = QWidget()
        layout = QVBoxLayout(panel)

        # Image selection group
        image_group = QGroupBox("Image Selection")
        image_layout = QVBoxLayout()

        # Load images button
        self.load_btn = QPushButton("📁 Load Images")
        self.load_btn.setMinimumHeight(40)
        self.load_btn.clicked.connect(self.load_images)
        image_layout.addWidget(self.load_btn)

        # Image list
        self.image_list = QListWidget()
        self.image_list.setMinimumHeight(200)
        image_layout.addWidget(QLabel("Loaded Images:"))
        image_layout.addWidget(self.image_list)

        # Clear button
        self.clear_btn = QPushButton("Clear All")
        self.clear_btn.clicked.connect(self.clear_images)
        image_layout.addWidget(self.clear_btn)

        image_group.setLayout(image_layout)
        layout.addWidget(image_group)

        # Reconstruction group
        recon_group = QGroupBox("3D Reconstruction")
        recon_layout = QVBoxLayout()

        # Start reconstruction button
        self.recon_btn = QPushButton("🚀 Start Reconstruction")
        self.recon_btn.setMinimumHeight(50)
        self.recon_btn.setEnabled(False)
        self.recon_btn.clicked.connect(self.start_reconstruction)
        recon_layout.addWidget(self.recon_btn)

        # Progress bar
        self.progress_bar = QProgressBar()
        self.progress_bar.setMinimumHeight(25)
        recon_layout.addWidget(QLabel("Progress:"))
        recon_layout.addWidget(self.progress_bar)

        # Status label
        self.status_label = QLabel("No reconstruction running")
        self.status_label.setWordWrap(True)
        recon_layout.addWidget(self.status_label)

        recon_group.setLayout(recon_layout)
        layout.addWidget(recon_group)

        # Export group
        export_group = QGroupBox("Export Options")
        export_layout = QVBoxLayout()

        # Format selection
        export_layout.addWidget(QLabel("Export Format:"))
        self.format_combo = QComboBox()
        self.format_combo.addItems(['PLY (Point Cloud)', 'OBJ (Mesh)', 'STL (Mesh)'])
        export_layout.addWidget(self.format_combo)

        # Export button
        self.export_btn = QPushButton("💾 Export Model")
        self.export_btn.setMinimumHeight(40)
        self.export_btn.setEnabled(False)
        self.export_btn.clicked.connect(self.export_model)
        export_layout.addWidget(self.export_btn)

        # View 3D button
        self.view_btn = QPushButton("👁 View 3D Model")
        self.view_btn.setMinimumHeight(40)
        self.view_btn.setEnabled(False)
        self.view_btn.clicked.connect(self.open_3d_viewer)
        export_layout.addWidget(self.view_btn)

        export_group.setLayout(export_layout)
        layout.addWidget(export_group)

        layout.addStretch()

        return panel

    def create_right_panel(self) -> QWidget:
        """Create right panel for visualization and logs"""
        panel = QWidget()
        layout = QVBoxLayout(panel)

        # Statistics group
        stats_group = QGroupBox("Reconstruction Statistics")
        stats_layout = QGridLayout()

        self.stat_images = QLabel("Images: 0")
        self.stat_features = QLabel("Features: 0")
        self.stat_matches = QLabel("Matches: 0")
        self.stat_points = QLabel("3D Points: 0")

        stats_layout.addWidget(self.stat_images, 0, 0)
        stats_layout.addWidget(self.stat_features, 0, 1)
        stats_layout.addWidget(self.stat_matches, 1, 0)
        stats_layout.addWidget(self.stat_points, 1, 1)

        stats_group.setLayout(stats_layout)
        layout.addWidget(stats_group)

        # Log viewer
        log_group = QGroupBox("Processing Log")
        log_layout = QVBoxLayout()

        self.log_text = QTextEdit()
        self.log_text.setReadOnly(True)
        self.log_text.setMinimumHeight(400)
        log_layout.addWidget(self.log_text)

        # Clear log button
        clear_log_btn = QPushButton("Clear Log")
        clear_log_btn.clicked.connect(self.log_text.clear)
        log_layout.addWidget(clear_log_btn)

        log_group.setLayout(log_layout)
        layout.addWidget(log_group)

        return panel

    def apply_windows11_style(self):
        """Apply Windows 11 inspired styling"""
        style = """
        QMainWindow {
            background-color: #f3f3f3;
        }
        QGroupBox {
            font-weight: bold;
            border: 2px solid #e0e0e0;
            border-radius: 8px;
            margin-top: 12px;
            padding-top: 10px;
            background-color: white;
        }
        QGroupBox::title {
            subcontrol-origin: margin;
            left: 10px;
            padding: 0 5px;
        }
        QPushButton {
            background-color: #0078d4;
            color: white;
            border: none;
            border-radius: 6px;
            padding: 8px;
            font-weight: bold;
            font-size: 11pt;
        }
        QPushButton:hover {
            background-color: #106ebe;
        }
        QPushButton:pressed {
            background-color: #005a9e;
        }
        QPushButton:disabled {
            background-color: #cccccc;
            color: #888888;
        }
        QProgressBar {
            border: 2px solid #e0e0e0;
            border-radius: 6px;
            text-align: center;
            background-color: white;
        }
        QProgressBar::chunk {
            background-color: #0078d4;
            border-radius: 4px;
        }
        QListWidget {
            border: 2px solid #e0e0e0;
            border-radius: 6px;
            background-color: white;
            padding: 5px;
        }
        QTextEdit {
            border: 2px solid #e0e0e0;
            border-radius: 6px;
            background-color: white;
            padding: 5px;
            font-family: Consolas, monospace;
        }
        QComboBox {
            border: 2px solid #e0e0e0;
            border-radius: 6px;
            padding: 5px;
            background-color: white;
        }
        QLabel {
            color: #1f1f1f;
        }
        QMenuBar {
            background-color: white;
            border-bottom: 1px solid #e0e0e0;
        }
        QMenuBar::item {
            padding: 5px 10px;
        }
        QMenuBar::item:selected {
            background-color: #e5f3ff;
        }
        QMenu {
            background-color: white;
            border: 1px solid #e0e0e0;
        }
        QMenu::item:selected {
            background-color: #e5f3ff;
        }
        """
        self.setStyleSheet(style)

    def load_images(self):
        """Load images from file dialog"""
        files, _ = QFileDialog.getOpenFileNames(
            self,
            "Select Images",
            "",
            "Images (*.png *.jpg *.jpeg *.bmp *.tiff *.tif)"
        )

        if files:
            self.image_paths = files
            self.image_list.clear()
            for file in files:
                self.image_list.addItem(Path(file).name)

            self.log(f"Loaded {len(files)} images")
            self.recon_btn.setEnabled(len(files) >= 2)
            self.stat_images.setText(f"Images: {len(files)}")

            if len(files) < 2:
                self.log("⚠ Warning: At least 2 images required for reconstruction")

    def clear_images(self):
        """Clear all loaded images"""
        self.image_paths = []
        self.image_list.clear()
        self.recon_btn.setEnabled(False)
        self.stat_images.setText("Images: 0")
        self.log("Cleared all images")

    def start_reconstruction(self):
        """Start the 3D reconstruction process"""
        if len(self.image_paths) < 2:
            QMessageBox.warning(
                self,
                "Insufficient Images",
                "Please load at least 2 images for reconstruction."
            )
            return

        self.log("=" * 60)
        self.log("Starting 3D reconstruction...")
        self.log("=" * 60)

        # Disable buttons during processing
        self.recon_btn.setEnabled(False)
        self.load_btn.setEnabled(False)
        self.export_btn.setEnabled(False)
        self.view_btn.setEnabled(False)

        # Reset progress
        self.progress_bar.setValue(0)

        # Start worker thread
        self.worker = ReconstructionWorker(self.engine, self.image_paths)
        self.worker.progress.connect(self.update_progress)
        self.worker.status.connect(self.update_status)
        self.worker.finished.connect(self.reconstruction_finished)
        self.worker.start()

    def update_progress(self, value):
        """Update progress bar"""
        self.progress_bar.setValue(value)

    def update_status(self, message):
        """Update status label and log"""
        self.status_label.setText(message)
        self.log(message)
        self.status_bar.showMessage(message)

    def reconstruction_finished(self, success, message):
        """Handle reconstruction completion"""
        self.log(message)

        if success:
            self.log("✅ Reconstruction completed successfully!")

            # Update statistics
            stats = self.engine.get_reconstruction_stats()
            self.stat_images.setText(f"Images: {stats['num_images']}")
            self.stat_points.setText(f"3D Points: {stats['num_points']}")

            if stats['num_features_per_image']:
                avg_features = sum(stats['num_features_per_image']) // len(stats['num_features_per_image'])
                self.stat_features.setText(f"Features: {avg_features} avg")

            if stats['num_matches_per_pair']:
                avg_matches = sum(stats['num_matches_per_pair']) // len(stats['num_matches_per_pair'])
                self.stat_matches.setText(f"Matches: {avg_matches} avg")

            # Enable export and view buttons
            self.export_btn.setEnabled(True)
            self.view_btn.setEnabled(True)

            QMessageBox.information(
                self,
                "Success",
                f"3D reconstruction completed!\n\n{stats['num_points']} points reconstructed."
            )
        else:
            self.log(f"❌ Reconstruction failed: {message}")
            QMessageBox.critical(
                self,
                "Reconstruction Failed",
                f"An error occurred during reconstruction:\n\n{message}"
            )

        # Re-enable buttons
        self.recon_btn.setEnabled(True)
        self.load_btn.setEnabled(True)
        self.status_label.setText("Ready")

    def export_model(self):
        """Export the reconstructed model"""
        if self.engine.get_point_cloud() is None:
            QMessageBox.warning(
                self,
                "No Model",
                "Please complete reconstruction before exporting."
            )
            return

        # Get format
        format_map = {
            'PLY (Point Cloud)': 'ply',
            'OBJ (Mesh)': 'obj',
            'STL (Mesh)': 'stl'
        }
        selected_format = format_map[self.format_combo.currentText()]

        # File dialog
        filepath, _ = QFileDialog.getSaveFileName(
            self,
            "Export Model",
            f"reconstruction.{selected_format}",
            f"{selected_format.upper()} Files (*.{selected_format})"
        )

        if filepath:
            self.log(f"Exporting to {filepath}...")
            success = self.engine.export_point_cloud(filepath, selected_format)

            if success:
                self.log(f"✅ Successfully exported to {filepath}")
                QMessageBox.information(
                    self,
                    "Export Successful",
                    f"Model exported to:\n{filepath}"
                )
            else:
                self.log("❌ Export failed")
                QMessageBox.critical(
                    self,
                    "Export Failed",
                    "Failed to export model. Check the log for details."
                )

    def open_3d_viewer(self):
        """Open 3D viewer window"""
        if self.engine.get_point_cloud() is None:
            QMessageBox.warning(
                self,
                "No Model",
                "Please complete reconstruction before viewing."
            )
            return

        self.log("Opening 3D viewer...")
        import open3d as o3d
        o3d.visualization.draw_geometries(
            [self.engine.get_point_cloud()],
            window_name="3D Reconstruction - Point Cloud Viewer",
            width=1024,
            height=768
        )

    def show_about(self):
        """Show about dialog"""
        QMessageBox.about(
            self,
            "About 3D Reconstruction Studio",
            "<h2>3D Reconstruction Studio</h2>"
            "<p><b>Version:</b> 1.0.0</p>"
            "<p><b>Platform:</b> Windows 11</p>"
            "<p>Professional 3D reconstruction application using "
            "Structure from Motion (SfM) and photogrammetry techniques.</p>"
            "<p><b>Features:</b></p>"
            "<ul>"
            "<li>Multi-image 3D reconstruction</li>"
            "<li>Feature detection and matching</li>"
            "<li>Point cloud generation</li>"
            "<li>Mesh reconstruction</li>"
            "<li>Multiple export formats (PLY, OBJ, STL)</li>"
            "</ul>"
        )

    def log(self, message):
        """Add message to log viewer"""
        self.log_text.append(message)
        self.logger.info(message)
