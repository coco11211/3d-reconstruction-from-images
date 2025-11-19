"""
3D Reconstruction Engine
Core module for Structure from Motion and 3D reconstruction
"""

import cv2
import numpy as np
import open3d as o3d
from typing import List, Tuple, Optional, Dict
import logging
from pathlib import Path


class ReconstructionEngine:
    """Main 3D reconstruction engine using Structure from Motion"""

    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.images = []
        self.image_paths = []
        self.keypoints_list = []
        self.descriptors_list = []
        self.matches_list = []
        self.point_cloud = None
        self.camera_matrices = []

        # Feature detector (SIFT)
        self.detector = cv2.SIFT_create(nfeatures=2000)

        # Matcher
        self.matcher = cv2.BFMatcher(cv2.NORM_L2, crossCheck=False)

        # Camera intrinsic parameters (will be calibrated)
        self.K = None

    def load_images(self, image_paths: List[str]) -> bool:
        """Load images from file paths"""
        try:
            self.images = []
            self.image_paths = []

            for path in image_paths:
                img = cv2.imread(path)
                if img is None:
                    self.logger.error(f"Failed to load image: {path}")
                    continue

                # Convert to RGB
                img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
                self.images.append(img)
                self.image_paths.append(path)

            self.logger.info(f"Loaded {len(self.images)} images")
            return len(self.images) > 1

        except Exception as e:
            self.logger.error(f"Error loading images: {e}")
            return False

    def detect_features(self, progress_callback=None) -> bool:
        """Detect and extract features from all images"""
        try:
            self.keypoints_list = []
            self.descriptors_list = []

            total = len(self.images)
            for i, img in enumerate(self.images):
                # Convert to grayscale
                gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)

                # Detect keypoints and compute descriptors
                keypoints, descriptors = self.detector.detectAndCompute(gray, None)

                self.keypoints_list.append(keypoints)
                self.descriptors_list.append(descriptors)

                self.logger.info(f"Image {i+1}: Detected {len(keypoints)} features")

                if progress_callback:
                    progress_callback(int((i + 1) / total * 100))

            return True

        except Exception as e:
            self.logger.error(f"Error detecting features: {e}")
            return False

    def match_features(self, progress_callback=None) -> bool:
        """Match features between consecutive image pairs"""
        try:
            self.matches_list = []

            total = len(self.descriptors_list) - 1
            for i in range(len(self.descriptors_list) - 1):
                # Match descriptors between consecutive images
                matches = self.matcher.knnMatch(
                    self.descriptors_list[i],
                    self.descriptors_list[i + 1],
                    k=2
                )

                # Apply ratio test (Lowe's ratio test)
                good_matches = []
                for match_pair in matches:
                    if len(match_pair) == 2:
                        m, n = match_pair
                        if m.distance < 0.75 * n.distance:
                            good_matches.append(m)

                self.matches_list.append(good_matches)
                self.logger.info(f"Matched pair {i}-{i+1}: {len(good_matches)} good matches")

                if progress_callback:
                    progress_callback(int((i + 1) / total * 100))

            return True

        except Exception as e:
            self.logger.error(f"Error matching features: {e}")
            return False

    def estimate_camera_matrix(self) -> np.ndarray:
        """Estimate camera intrinsic matrix from image dimensions"""
        if not self.images:
            return None

        # Get image dimensions
        h, w = self.images[0].shape[:2]

        # Estimate focal length (typical approximation)
        focal_length = max(w, h)

        # Principal point (image center)
        cx, cy = w / 2, h / 2

        # Camera matrix
        K = np.array([
            [focal_length, 0, cx],
            [0, focal_length, cy],
            [0, 0, 1]
        ], dtype=np.float64)

        self.K = K
        return K

    def reconstruct_3d(self, progress_callback=None) -> bool:
        """Perform 3D reconstruction using Structure from Motion"""
        try:
            if len(self.images) < 2:
                self.logger.error("Need at least 2 images for reconstruction")
                return False

            # Estimate camera matrix if not set
            if self.K is None:
                self.estimate_camera_matrix()

            # Initialize point cloud
            points_3d = []
            colors = []

            # Process each pair of images
            total_pairs = len(self.matches_list)
            for pair_idx in range(total_pairs):
                if len(self.matches_list[pair_idx]) < 8:
                    self.logger.warning(f"Not enough matches for pair {pair_idx}")
                    continue

                # Get matched points
                pts1 = np.float32([
                    self.keypoints_list[pair_idx][m.queryIdx].pt
                    for m in self.matches_list[pair_idx]
                ])
                pts2 = np.float32([
                    self.keypoints_list[pair_idx + 1][m.trainIdx].pt
                    for m in self.matches_list[pair_idx]
                ])

                # Find essential matrix
                E, mask = cv2.findEssentialMat(
                    pts1, pts2, self.K,
                    method=cv2.RANSAC,
                    prob=0.999,
                    threshold=1.0
                )

                if E is None:
                    continue

                # Recover pose
                _, R, t, mask_pose = cv2.recoverPose(E, pts1, pts2, self.K)

                # Triangulate points
                # Projection matrices
                P1 = np.hstack([np.eye(3), np.zeros((3, 1))])
                P2 = np.hstack([R, t])

                P1 = self.K @ P1
                P2 = self.K @ P2

                # Triangulate
                points_4d = cv2.triangulatePoints(P1, P2, pts1.T, pts2.T)
                points_3d_pair = points_4d[:3] / points_4d[3]
                points_3d_pair = points_3d_pair.T

                # Filter points (remove outliers)
                mask_valid = (mask_pose.ravel() == 255) & (points_3d_pair[:, 2] > 0)
                valid_points = points_3d_pair[mask_valid]

                # Get colors from first image
                for pt_idx, (is_valid, pt_2d) in enumerate(zip(mask_valid, pts1)):
                    if is_valid:
                        x, y = int(pt_2d[0]), int(pt_2d[1])
                        if 0 <= x < self.images[pair_idx].shape[1] and 0 <= y < self.images[pair_idx].shape[0]:
                            color = self.images[pair_idx][y, x] / 255.0
                            colors.append(color)

                points_3d.extend(valid_points)

                self.logger.info(f"Pair {pair_idx}: Triangulated {len(valid_points)} points")

                if progress_callback:
                    progress_callback(int((pair_idx + 1) / total_pairs * 100))

            if len(points_3d) == 0:
                self.logger.error("No 3D points reconstructed")
                return False

            # Create Open3D point cloud
            points_3d = np.array(points_3d)
            colors = np.array(colors[:len(points_3d)])  # Match dimensions

            # Ensure we have colors for all points
            if len(colors) < len(points_3d):
                # Pad with gray color
                padding = np.ones((len(points_3d) - len(colors), 3)) * 0.5
                colors = np.vstack([colors, padding])

            self.point_cloud = o3d.geometry.PointCloud()
            self.point_cloud.points = o3d.utility.Vector3dVector(points_3d)
            self.point_cloud.colors = o3d.utility.Vector3dVector(colors)

            # Statistical outlier removal
            self.point_cloud, _ = self.point_cloud.remove_statistical_outlier(
                nb_neighbors=20,
                std_ratio=2.0
            )

            self.logger.info(f"Final point cloud: {len(self.point_cloud.points)} points")
            return True

        except Exception as e:
            self.logger.error(f"Error in 3D reconstruction: {e}")
            import traceback
            traceback.print_exc()
            return False

    def get_point_cloud(self) -> Optional[o3d.geometry.PointCloud]:
        """Get the reconstructed point cloud"""
        return self.point_cloud

    def export_point_cloud(self, filepath: str, format: str = 'ply') -> bool:
        """Export point cloud to file"""
        try:
            if self.point_cloud is None:
                self.logger.error("No point cloud to export")
                return False

            filepath = str(filepath)
            if not filepath.endswith(f'.{format}'):
                filepath += f'.{format}'

            if format.lower() == 'ply':
                o3d.io.write_point_cloud(filepath, self.point_cloud)
            elif format.lower() in ['obj', 'stl']:
                # Convert to mesh first
                mesh = self.create_mesh_from_point_cloud()
                if mesh:
                    if format.lower() == 'obj':
                        o3d.io.write_triangle_mesh(filepath, mesh)
                    elif format.lower() == 'stl':
                        o3d.io.write_triangle_mesh(filepath, mesh)
                else:
                    return False
            else:
                self.logger.error(f"Unsupported format: {format}")
                return False

            self.logger.info(f"Exported to {filepath}")
            return True

        except Exception as e:
            self.logger.error(f"Error exporting point cloud: {e}")
            return False

    def create_mesh_from_point_cloud(self) -> Optional[o3d.geometry.TriangleMesh]:
        """Create mesh from point cloud using Poisson reconstruction"""
        try:
            if self.point_cloud is None:
                return None

            # Estimate normals
            self.point_cloud.estimate_normals(
                search_param=o3d.geometry.KDTreeSearchParamHybrid(radius=0.1, max_nn=30)
            )

            # Poisson surface reconstruction
            mesh, densities = o3d.geometry.TriangleMesh.create_from_point_cloud_poisson(
                self.point_cloud,
                depth=9
            )

            # Remove low density vertices
            vertices_to_remove = densities < np.quantile(densities, 0.1)
            mesh.remove_vertices_by_mask(vertices_to_remove)

            return mesh

        except Exception as e:
            self.logger.error(f"Error creating mesh: {e}")
            return None

    def get_reconstruction_stats(self) -> Dict:
        """Get statistics about the reconstruction"""
        stats = {
            'num_images': len(self.images),
            'num_points': 0,
            'num_features_per_image': [],
            'num_matches_per_pair': []
        }

        if self.point_cloud:
            stats['num_points'] = len(self.point_cloud.points)

        for kp in self.keypoints_list:
            stats['num_features_per_image'].append(len(kp))

        for matches in self.matches_list:
            stats['num_matches_per_pair'].append(len(matches))

        return stats
