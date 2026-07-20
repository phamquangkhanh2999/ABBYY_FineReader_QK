from abc import ABC, abstractmethod
from typing import List, Dict, Any
import numpy as np
from models.document import DocumentPage

class BaseOCREngine(ABC):
    @abstractmethod
    def recognize(self, image: np.ndarray, lang: str = "vi") -> DocumentPage:
        """
        Nhận diện chữ trong ảnh.
        Đầu vào: đường dẫn ảnh và ngôn ngữ.
        Đầu ra: List các block chữ, mỗi block có định dạng:
        {
            "text": "Nội dung",
            "confidence": 0.95,
            "box": [[x1,y1], [x2,y2], [x3,y3], [x4,y4]]
        }
        """
        pass

    @abstractmethod
    def name(self) -> str:
        """Trả về tên của Engine."""
        pass
