from dataclasses import dataclass, field
from typing import List

@dataclass
class Run:
    text: str
    font_family: str = "Arial"
    font_size: float = 12
    bold: bool = False
    italic: bool = False
    color: str = "#000000"
    x: float = 0
    y: float = 0

@dataclass
class Paragraph:
    runs: List[Run] = field(default_factory=list)
    alignment: str = "left"
    indent: float = 0
    y: float = 0 # To sort paragraphs correctly

@dataclass
class Page:
    number: int
    width: float
    height: float
    paragraphs: List[Paragraph] = field(default_factory=list)

@dataclass
class DocumentModel:
    pages: List[Page] = field(default_factory=list)
    filename: str = ""
