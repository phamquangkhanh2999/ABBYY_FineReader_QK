from abc import ABC, abstractmethod
import numpy as np
from models.document import DocumentPage

class OCREngine(ABC):
    @abstractmethod
    def recognize(self, image: np.ndarray, lang: str = 'vi') -> DocumentPage:
        """
        Nhận diện văn bản từ ảnh và trả về cấu trúc DocumentPage
        """
        pass
