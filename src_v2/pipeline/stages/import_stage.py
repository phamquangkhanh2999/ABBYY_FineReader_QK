from typing import Dict, Any
from ..interfaces import IPipelineStage
from ...project.session import ProjectSession
import cv2
import numpy as np

class ImportStage(IPipelineStage):
    """
    Loads raw files (Images/PDFs) and prepares them for processing.
    """
    def get_name(self) -> str:
        return "Import Stage"

    def execute(self, session: ProjectSession, config: Dict[str, Any]) -> bool:
        if not session.source_files:
            return False
            
        # For this mock, we just load images and store them in the session
        # Real implementation would use src_v2/importer/ modules
        session.loaded_images = []
        for file_path in session.source_files:
            try:
                # Basic cv2 image load
                with open(file_path, "rb") as f:
                    chunk = f.read()
                chunk_arr = np.frombuffer(chunk, dtype=np.uint8)
                img = cv2.imdecode(chunk_arr, cv2.IMREAD_COLOR)
                if img is not None:
                    session.loaded_images.append(img)
            except Exception as e:
                print(f"Failed to load {file_path}: {e}")
                
        return len(session.loaded_images) > 0
