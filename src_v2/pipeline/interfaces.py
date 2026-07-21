from abc import ABC, abstractmethod
from typing import Any, Dict

class IPipelineStage(ABC):
    """
    Base interface for all Pipeline Plugins.
    """
    @abstractmethod
    def get_name(self) -> str:
        pass

    @abstractmethod
    def execute(self, project_context: Any, config: Dict[str, Any]) -> bool:
        """
        Executes the stage. Modifies the project_context (which holds the DocumentModel) in place.
        Returns True on success, False on failure.
        """
        pass
