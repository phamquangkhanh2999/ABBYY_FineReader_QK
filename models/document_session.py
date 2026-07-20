import time
import uuid
from typing import List, Dict
from models.workflow_status import WorkflowStatus

class DocumentSession:
    def __init__(self, name: str = "New Document"):
        self.id = str(uuid.uuid4())
        self.name = name
        self.created_at = time.time()
        self.updated_at = self.created_at
        
        # Source info
        self.source_type = ""
        self.source_filepath = ""
        
        # Pages info
        self.total_pages = 0
        self.image_paths: List[str] = []
        
        # Processing status
        self.scan_status = WorkflowStatus.PENDING
        self.ocr_status = WorkflowStatus.PENDING
        self.compare_status = WorkflowStatus.PENDING
        self.export_status = WorkflowStatus.PENDING
        
        # Workspace
        self.workspace_root = ""
        
        # Results
        self.pdf_path = ""
        self.report_path = ""

    def update(self):
        self.updated_at = time.time()
