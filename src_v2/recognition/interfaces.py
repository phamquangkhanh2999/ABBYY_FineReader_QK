from abc import ABC, abstractmethod
from typing import Any, Dict
from ..document.physical.models import PhysicalPage

class IRecognitionProvider(ABC):
    """
    Base interface for Document Intelligence Providers (RapidOCR, Windows OCR, Azure, etc.)
    """
    @abstractmethod
    def get_provider_id(self) -> str:
        """Unique identifier for this provider."""
        pass

    @abstractmethod
    def recognize(self, image_source: Any, config: Dict[str, Any]) -> PhysicalPage:
        """
        Processes an image and returns a PhysicalPage containing low-level 
        spans, glyphs, baselines, and confidence scores.
        """
        pass
