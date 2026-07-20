import fitz
from models.pdf_object import TextObject
from utils.logger import logger

class PDFTextEditor:
    @staticmethod
    def replace_text(doc: fitz.Document, page_num: int, old_obj: TextObject, new_text: str):
        if not doc or page_num < 0 or page_num >= doc.page_count:
            return False
            
        page = doc.load_page(page_num)
        rect = fitz.Rect(old_obj.bbox)
        
        try:
            # 1. Redact text cũ
            page.add_redact_annot(rect, fill=(1,1,1)) # Xóa bằng màu trắng (có thể lấy màu nền nếu cần)
            page.apply_redactions()
            
            # 2. Chèn text mới với Standard Font
            # Dùng font Helvetica mặc định để tránh lỗi embedded font
            page.insert_textbox(
                rect, 
                new_text, 
                fontsize=old_obj.font_size, 
                fontname="helv", 
                color=old_obj.color,
                align=0 # Trái
            )
            logger.info(f"PDFTextEditor: Thay thế text thành công ở trang {page_num}")
            return True
        except Exception as e:
            logger.error(f"PDFTextEditor: Lỗi thay thế text: {e}")
            return False
