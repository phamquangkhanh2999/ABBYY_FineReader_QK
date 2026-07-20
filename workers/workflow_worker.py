from PySide6.QtCore import QThread, Signal
from core.workflow_engine import WorkflowEngine
from models.document_session import DocumentSession
from utils.logger import logger
import traceback

class WorkflowWorker(QThread):
    progress = Signal(str, int)
    finished = Signal(DocumentSession, bool) # session, success
    error = Signal(str)

    def __init__(self, engine: WorkflowEngine, session: DocumentSession):
        super().__init__()
        self.engine = engine
        self.session = session

    def run(self):
        try:
            success = self.engine.run(self.session, self.progress.emit)
            self.finished.emit(self.session, success)
        except Exception as e:
            logger.error(f"Lỗi hệ thống trong Workflow Worker: {e}\n{traceback.format_exc()}")
            self.error.emit(str(e))
