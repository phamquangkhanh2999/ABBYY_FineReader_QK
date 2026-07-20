import os
from utils.logger import logger

class WorkspaceManager:
    def __init__(self, use_appdata=True):
        if use_appdata:
            self.base_dir = os.path.join(os.environ.get('LOCALAPPDATA', ''), 'OCR_PDF_Pro', 'workspace')
        else:
            self.base_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'workspace')
            
        os.makedirs(self.base_dir, exist_ok=True)
        logger.info(f"Workspace Manager initialized at {self.base_dir}")

    def create_project_workspace(self, session_id: str) -> str:
        project_dir = os.path.join(self.base_dir, f"Project_{session_id}")
        
        # Tạo các thư mục con
        subdirs = ['source', 'images', 'ocr', 'pdf', 'compare', 'export']
        for sub in subdirs:
            os.makedirs(os.path.join(project_dir, sub), exist_ok=True)
            
        return project_dir
