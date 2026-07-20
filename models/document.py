from typing import List, Dict, Any
from models.ocr_block import OCRBlock

class DocumentPage:
    def __init__(self, page_number: int):
        self.page_number = page_number
        self.blocks: List[OCRBlock] = []

    def add_block(self, block: OCRBlock):
        self.blocks.append(block)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "page": self.page_number,
            "blocks": [block.to_dict() for block in self.blocks]
        }

class DocumentText:
    def __init__(self):
        self.pages: List[DocumentPage] = []

    def add_page(self, page: DocumentPage):
        self.pages.append(page)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "pages": [page.to_dict() for page in self.pages]
        }
