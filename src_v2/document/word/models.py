from dataclasses import dataclass, field
from typing import List, Dict, Optional, Any

@dataclass
class Style:
    font_name: str = "Arial"
    font_size: float = 11.0
    is_bold: bool = False
    is_italic: bool = False
    is_underline: bool = False
    color: str = "#000000"

@dataclass
class Run:
    text: str
    style: Style = field(default_factory=Style)

@dataclass
class Paragraph:
    runs: List[Run] = field(default_factory=list)
    alignment: str = "LEFT" # LEFT, CENTER, RIGHT, JUSTIFY
    line_spacing: float = 1.0
    space_before: float = 0.0
    space_after: float = 0.0
    style_name: str = "Normal"

@dataclass
class Cell:
    paragraphs: List[Paragraph] = field(default_factory=list)
    grid_span: int = 1
    v_merge: Optional[str] = None # 'restart' or 'continue'

@dataclass
class Row:
    cells: List[Cell] = field(default_factory=list)

@dataclass
class Table:
    rows: List[Row] = field(default_factory=list)
    style_name: str = "Table Grid"

@dataclass
class Section:
    elements: List[Any] = field(default_factory=list) # Paragraphs, Tables, Images...
    page_width: float = 8.5 * 72 # In points
    page_height: float = 11 * 72
    margin_top: float = 72
    margin_bottom: float = 72
    margin_left: float = 72
    margin_right: float = 72
    num_columns: int = 1

@dataclass
class WordDocument:
    metadata: Dict[str, str] = field(default_factory=dict)
    styles: Dict[str, Style] = field(default_factory=dict)
    sections: List[Section] = field(default_factory=list)
