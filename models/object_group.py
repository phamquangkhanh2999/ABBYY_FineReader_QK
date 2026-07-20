from models.pdf_object import PDFObject
from typing import List

class ObjectGroup(PDFObject):
    """
    Interface/Base class chuẩn bị cho tính năng Group ở các Phase sau.
    Cho phép gom nhóm nhiều PDFObject lại thành một thực thể duy nhất để thao tác.
    """
    def __init__(self, page_number: int, objects: List[PDFObject]):
        # Tạm tính bounding box bao trùm tất cả objects
        min_x = min([obj.bbox[0] for obj in objects]) if objects else 0
        min_y = min([obj.bbox[1] for obj in objects]) if objects else 0
        max_x = max([obj.bbox[2] for obj in objects]) if objects else 0
        max_y = max([obj.bbox[3] for obj in objects]) if objects else 0
        
        super().__init__(page_number, (min_x, min_y, max_x, max_y))
        self.type = "group"
        self.objects = objects
