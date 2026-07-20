import fitz
from models.pdf_object import ImageObject, PDFObject
from utils.logger import logger

class PDFImageEditor:
    @staticmethod
    def replace_image(doc: fitz.Document, page_num: int, old_obj: ImageObject, new_image_path: str):
        if not doc or page_num < 0 or page_num >= doc.page_count:
            return False
            
        page = doc.load_page(page_num)
        rect = fitz.Rect(old_obj.bbox)
        
        try:
            # 1. Redact hình ảnh cũ
            page.add_redact_annot(rect, fill=(1,1,1))
            page.apply_redactions()
            
            # 2. Chèn ảnh mới
            page.insert_image(rect, filename=new_image_path)
            logger.info(f"PDFImageEditor: Đã thay thế ảnh tại trang {page_num}")
            return True
        except Exception as e:
            logger.error(f"PDFImageEditor: Lỗi thay thế ảnh: {e}")
            return False

    @staticmethod
    def delete_object(doc: fitz.Document, page_num: int, obj: PDFObject):
        if not doc or page_num < 0 or page_num >= doc.page_count:
            return False
            
        page = doc.load_page(page_num)
        rect = fitz.Rect(obj.bbox)
        
        try:
            # Redact xóa
            page.add_redact_annot(rect, fill=(1,1,1))
            page.apply_redactions()
            logger.info(f"PDFImageEditor: Đã xóa object tại trang {page_num}")
            return True
        except Exception as e:
            logger.error(f"PDFImageEditor: Lỗi xóa object: {e}")
            return False
            
    @staticmethod
    def transform_object(doc: fitz.Document, page_num: int, obj: PDFObject, new_bbox: tuple, image_path: str = None, text_content: str = None):
        """Di chuyển hoặc thay đổi kích thước. Redact vùng cũ, insert ở vùng mới."""
        if not doc or page_num < 0 or page_num >= doc.page_count:
            return False
            
        page = doc.load_page(page_num)
        old_rect = fitz.Rect(obj.bbox)
        new_rect = fitz.Rect(new_bbox)
        
        try:
            # Xóa cũ
            page.add_redact_annot(old_rect, fill=(1,1,1))
            page.apply_redactions()
            
            # Chèn mới
            if obj.type == "image" and image_path:
                page.insert_image(new_rect, filename=image_path)
            elif obj.type == "text" and text_content:
                page.insert_textbox(new_rect, text_content, fontsize=getattr(obj, "font_size", 12), fontname="helv", color=getattr(obj, "color", (0,0,0)), align=0)
                
            logger.info(f"PDFImageEditor: Đã transform object sang vị trí mới {new_bbox}")
            return True
        except Exception as e:
            logger.error(f"PDFImageEditor: Lỗi transform object: {e}")
            return False
