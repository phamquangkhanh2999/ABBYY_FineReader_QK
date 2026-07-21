from dataclasses import dataclass, field
from typing import List, Optional
from ..physical.models import PhysicalSpan, BBox

@dataclass
class LogicalElement:
    bbox: BBox

@dataclass
class LogicalLine(LogicalElement):
    spans: List[PhysicalSpan] = field(default_factory=list)

@dataclass
class LogicalParagraph(LogicalElement):
    lines: List[LogicalLine] = field(default_factory=list)
    semantic_role: str = "NORMAL" # HEADING, FOOTER, HEADER, CAPTION, etc.
    
@dataclass
class LogicalCell(LogicalElement):
    row_idx: int = 0
    col_idx: int = 0
    row_span: int = 1
    col_span: int = 1
    content: List[LogicalParagraph] = field(default_factory=list)

@dataclass
class LogicalTable(LogicalElement):
    cells: List[LogicalCell] = field(default_factory=list)

@dataclass
class LogicalPage:
    page_num: int
    elements: List[LogicalElement] = field(default_factory=list)
