import fitz
from models.pdf_object import TextObject, ImageObject
from typing import List

class PDFObjectManager:
    @staticmethod
    def get_objects_at_page(page: fitz.Page, page_num: int) -> List:
        """Trích xuất TextObjects và ImageObjects chi tiết từ một trang PDF"""
        objects = []
        
        # Dùng 'dict' để lấy chi tiết text, font, size
        page_dict = page.get_text("dict")
        blocks = page_dict.get("blocks", [])
        
        for b in blocks:
            bbox = b.get("bbox", (0, 0, 0, 0))
            if b.get("type") == 0: # Text block
                # Nối text từ các line/span
                full_text = ""
                font = "Helvetica"
                size = 12.0
                color = (0,0,0)
                
                for line in b.get("lines", []):
                    line_text = ""
                    for span in line.get("spans", []):
                        line_text += span.get("text", "")
                        font = span.get("font", font)
                        size = span.get("size", size)
                        # PyMuPDF color là int, có thể cần chuyển đổi RGB. Để mặc định (0,0,0) cho đơn giản lúc này.
                    full_text += line_text + "\n"
                full_text = full_text.strip()
                
                obj = TextObject(page_num, bbox, full_text.strip(), font, size, color)
                objects.append(obj)
                
            elif b.get("type") == 1: # Image block
                # PyMuPDF block dạng dict chưa chứa info image chi tiết như get_image_info() nhưng cũng tạm đủ bounding box.
                obj = ImageObject(page_num, bbox)
                objects.append(obj)
                
        return objects
