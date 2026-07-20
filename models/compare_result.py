from typing import List

class DiffBlock:
    def __init__(self, old_text: str, new_text: str, status: str, page_num: int = 0):
        self.id = ""
        self.page_number = page_num
        self.old_text = old_text
        self.new_text = new_text
        self.status = status # 'added', 'removed', 'modified', 'unchanged'
        self.confidence = 1.0
        self.bbox_old = None
        self.bbox_new = None

    def __repr__(self):
        return f"<DiffBlock status='{self.status}' old='{self.old_text}' new='{self.new_text}'>"

class CompareResult:
    def __init__(self):
        self.diff_blocks: List[DiffBlock] = []
        self.original_doc_id = ""
        self.modified_doc_id = ""
        
    def add_block(self, block: DiffBlock):
        self.diff_blocks.append(block)
