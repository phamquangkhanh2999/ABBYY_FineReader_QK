from dataclasses import dataclass, field
from typing import List, Optional

@dataclass
class BBox:
    x0: float
    y0: float
    x1: float
    y1: float

    @property
    def width(self) -> float:
        return self.x1 - self.x0

    @property
    def height(self) -> float:
        return self.y1 - self.y0

@dataclass
class Glyph:
    char: str
    bbox: BBox
    confidence: float
    font_id: Optional[str] = None

@dataclass
class PhysicalSpan:
    text: str
    bbox: BBox
    confidence: float
    glyphs: List[Glyph] = field(default_factory=list)
    baseline: Optional[List[float]] = None # [x0, y0, x1, y1] for baseline vector
    rotation: float = 0.0

@dataclass
class PhysicalPage:
    page_num: int
    width: float
    height: float
    spans: List[PhysicalSpan] = field(default_factory=list)
    images: List[BBox] = field(default_factory=list) # Raw image regions detected
