from abc import ABC, abstractmethod
from models.document_session import DocumentSession
from typing import Callable

class WorkflowStep(ABC):
    @property
    @abstractmethod
    def name(self) -> str:
        pass

    @abstractmethod
    def execute(self, session: DocumentSession, progress_callback: Callable[[str, int], None]) -> bool:
        """Thực thi bước hiện tại. Gọi progress_callback(msg, percentage) để báo cáo. Trả về True nếu thành công."""
        pass
