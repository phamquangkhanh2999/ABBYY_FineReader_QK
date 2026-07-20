from PySide6.QtCore import QObject, Signal
from models.document_session import DocumentSession
from utils.workspace_manager import WorkspaceManager
from utils.logger import logger

class SessionManager(QObject):
    session_created = Signal(DocumentSession)
    session_updated = Signal(DocumentSession)
    session_closed = Signal(str)

    def __init__(self):
        super().__init__()
        self.workspace_mgr = WorkspaceManager()
        self.current_session = None

    def create_session(self, name: str = "New Document") -> DocumentSession:
        session = DocumentSession(name=name)
        session.workspace_root = self.workspace_mgr.create_project_workspace(session.id)
        self.current_session = session
        
        logger.info(f"Created new session: {session.id} at {session.workspace_root}")
        self.session_created.emit(session)
        
        return session

    def update_session(self, session: DocumentSession):
        session.update()
        self.session_updated.emit(session)
        
    def close_session(self):
        if self.current_session:
            logger.info(f"Closed session: {self.current_session.id}")
            sid = self.current_session.id
            self.current_session = None
            self.session_closed.emit(sid)
