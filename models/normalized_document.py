from typing import List, Dict, Any

class NormalizedBlock:
    def __init__(self, text: str, bbox: list = None, page_num: int = 1):
        self.text = text
        self.bbox = bbox # [x, y, w, h] nếu có (cho PDF/OCR)
        self.page_num = page_num

class NormalizedPage:
    def __init__(self, page_number: int):
        self.page_number = page_number
        self.blocks: List[NormalizedBlock] = []
        
    def add_block(self, block: NormalizedBlock):
        self.blocks.append(block)

    def get_full_text(self) -> str:
        return "\n".join(b.text for b in self.blocks)

class NormalizedDocument:
    def __init__(self, source_type: str, metadata: dict = None):
        self.id = ""
        self.source_type = source_type # 'pdf', 'docx', 'ocr'
        self.metadata = metadata or {}
        self.pages: List[NormalizedPage] = []
        
    def add_page(self, page: NormalizedPage):
        self.pages.append(page)
        
    def get_full_text(self) -> str:
        return "\n".join(p.get_full_text() for p in self.pages)
