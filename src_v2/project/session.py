import os
from typing import Dict, Any, Optional
from ..document.document_model import DocumentModel

class ProjectSession:
    """
    Manages the current working session, holding the DocumentModel,
    source files, settings, and cache paths.
    """
    def __init__(self, project_id: str, work_dir: str):
        self.project_id = project_id
        self.work_dir = work_dir
        self.document_model = DocumentModel()
        self.settings: Dict[str, Any] = {
            "profile": "Balanced",
            "language": "eng"
        }
        self.source_files: list[str] = []
        
        # Ensure work dir exists for caching/storage
        os.makedirs(self.work_dir, exist_ok=True)
        
    def add_source_file(self, path: str):
        self.source_files.append(path)
        
    def save(self):
        """Stub for persisting the project state to disk (JSON/Binary)."""
        pass
        
    def load(self):
        """Stub for loading a saved project state from disk."""
        pass
