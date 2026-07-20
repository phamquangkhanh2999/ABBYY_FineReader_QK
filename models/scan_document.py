import time
from typing import List

class ScanPage:
    def __init__(self, image_path: str, dpi: int, size: tuple):
        self.image_path = image_path
        self.dpi = dpi
        self.size = size # (width, height)
        self.timestamp = time.time()

class ScanDocument:
    def __init__(self):
        self.pages: List[ScanPage] = []

    def add_page(self, page: ScanPage):
        self.pages.append(page)
        
    def get_page_count(self) -> int:
        return len(self.pages)
