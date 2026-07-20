from typing import Dict, Any

class OCRBlock:
    def __init__(self, text: str, confidence: float, bbox: list):
        self.text = text
        self.confidence = confidence
        self.bbox = bbox  # [x, y, w, h] or list of points

    def to_dict(self) -> Dict[str, Any]:
        return {
            "text": self.text,
            "confidence": self.confidence,
            "bbox": self.bbox
        }

    def __repr__(self):
        return f"<OCRBlock text='{self.text}', conf={self.confidence:.2f}>"
