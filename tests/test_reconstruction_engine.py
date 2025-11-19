"""
Unit tests for ReconstructionEngine
"""

import pytest
import numpy as np
from pathlib import Path
import sys

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.core.reconstruction_engine import ReconstructionEngine


class TestReconstructionEngine:
    """Test cases for ReconstructionEngine class"""

    def test_initialization(self):
        """Test that engine initializes correctly"""
        engine = ReconstructionEngine()

        assert engine is not None
        assert engine.detector is not None
        assert engine.matcher is not None
        assert engine.images == []
        assert engine.point_cloud is None

    def test_estimate_camera_matrix(self):
        """Test camera matrix estimation"""
        engine = ReconstructionEngine()

        # Create a dummy image
        dummy_image = np.zeros((480, 640, 3), dtype=np.uint8)
        engine.images = [dummy_image]

        K = engine.estimate_camera_matrix()

        assert K is not None
        assert K.shape == (3, 3)
        assert K[0, 0] > 0  # Focal length should be positive
        assert K[1, 1] > 0
        assert K[2, 2] == 1

    def test_load_images_empty_list(self):
        """Test loading with empty image list"""
        engine = ReconstructionEngine()
        result = engine.load_images([])

        assert result is False
        assert len(engine.images) == 0

    def test_load_images_invalid_path(self):
        """Test loading with invalid image path"""
        engine = ReconstructionEngine()
        result = engine.load_images(["/invalid/path/image.jpg"])

        assert result is False

    def test_get_point_cloud_before_reconstruction(self):
        """Test getting point cloud before reconstruction"""
        engine = ReconstructionEngine()
        pc = engine.get_point_cloud()

        assert pc is None

    def test_get_reconstruction_stats_empty(self):
        """Test statistics with no data"""
        engine = ReconstructionEngine()
        stats = engine.get_reconstruction_stats()

        assert stats['num_images'] == 0
        assert stats['num_points'] == 0
        assert len(stats['num_features_per_image']) == 0


class TestReconstructionPipeline:
    """Integration tests for full reconstruction pipeline"""

    @pytest.fixture
    def engine(self):
        """Create engine instance for tests"""
        return ReconstructionEngine()

    def test_export_without_reconstruction(self, engine):
        """Test that export fails without reconstruction"""
        result = engine.export_point_cloud("test.ply", "ply")
        assert result is False

    def test_mesh_creation_without_point_cloud(self, engine):
        """Test mesh creation without point cloud"""
        mesh = engine.create_mesh_from_point_cloud()
        assert mesh is None


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
