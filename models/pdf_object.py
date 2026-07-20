import uuid
from typing import Tuple, List

class PDFObject:
    def __init__(self, page_number: int, bbox: Tuple[float, float, float, float], rotation: int = 0):
        self.id = str(uuid.uuid4())
        self.type = "base"
        self.page_number = page_number
        self.bbox = bbox # (x0, y0, x1, y1)
        self.rotation = rotation

class TextObject(PDFObject):
    def __init__(self, page_number: int, bbox: Tuple[float, float, float, float], text: str, font: str = "Helvetica", font_size: float = 12.0, color: Tuple[float,float,float] = (0,0,0)):
        super().__init__(page_number, bbox)
        self.type = "text"
        self.text = text
        self.font = font
        self.font_size = font_size
        self.color = color
        self.lines: List[str] = []

class ImageObject(PDFObject):
    def __init__(self, page_number: int, bbox: Tuple[float, float, float, float], xref: int = 0, width: int = 0, height: int = 0, colorspace: str = ""):
        super().__init__(page_number, bbox)
        self.type = "image"
        self.xref = xref
        self.width = width
        self.height = height
        self.colorspace = colorspace

class ShapeObject(PDFObject):
    def __init__(self, page_number: int, bbox: Tuple[float, float, float, float], shape_type: str = "rectangle"):
        super().__init__(page_number, bbox)
        self.type = "shape"
        self.shape_type = shape_type
