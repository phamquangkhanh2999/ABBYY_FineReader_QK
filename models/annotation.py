from enum import Enum
import uuid
import time
from typing import Tuple, List

class AnnotationType(Enum):
    HIGHLIGHT = "HIGHLIGHT"
    UNDERLINE = "UNDERLINE"
    STRIKEOUT = "STRIKEOUT"
    COMMENT = "COMMENT"
    STAMP = "STAMP"
    RECTANGLE = "RECTANGLE"
    DRAWING = "DRAWING"

class Annotation:
    def __init__(self, ann_type: AnnotationType, page_number: int, rect: Tuple[float, float, float, float]):
        self.id = str(uuid.uuid4())
        self.type = ann_type
        self.page_number = page_number
        self.rect = rect # (x0, y0, x1, y1) in PDF coordinates
        
        self.color = (1.0, 1.0, 0.0) # RGB yellow highlight by default
        self.opacity = 0.5
        self.content = "" # For comments/text
        
        self.author = "User"
        self.created_at = time.time()
        self.modified_at = self.created_at
        self.is_locked = False
