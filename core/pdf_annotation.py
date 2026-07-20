import fitz
from models.annotation import Annotation, AnnotationType
from utils.logger import logger

class PDFAnnotationManager:
    def __init__(self, doc: fitz.Document):
        self.doc = doc

    def add_annotation(self, ann: Annotation) -> fitz.Annot:
        """Thêm một annotation vào file PDF (trên bộ nhớ)"""
        if not self.doc or ann.page_number < 0 or ann.page_number >= self.doc.page_count:
            logger.error("PDFAnnotationManager: Lỗi, trang không hợp lệ.")
            return None
            
        page = self.doc.load_page(ann.page_number)
        rect = fitz.Rect(ann.rect)
        pdf_ann = None
        
        if ann.type == AnnotationType.HIGHLIGHT:
            pdf_ann = page.add_highlight_annot(rect)
            pdf_ann.set_colors(stroke=ann.color)
        elif ann.type == AnnotationType.COMMENT:
            # Dùng Text annotation (biểu tượng comment)
            point = fitz.Point(rect.x0, rect.y0)
            pdf_ann = page.add_text_annot(point, ann.content)
            pdf_ann.set_colors(stroke=ann.color)
        elif ann.type == AnnotationType.STAMP:
            # Placeholder cho stamp
            pdf_ann = page.add_rect_annot(rect)
            pdf_ann.set_colors(stroke=(1.0, 0.0, 0.0)) # Red
        else:
            logger.warning(f"Chưa hỗ trợ annotation type: {ann.type}")
            return None

        if pdf_ann:
            pdf_ann.update()
            logger.info(f"Đã thêm Annotation {ann.type.name} vào trang {ann.page_number}")
            
        return pdf_ann

    def remove_annotation(self, page_num: int, pdf_ann: fitz.Annot):
        """Xoá annotation khỏi file PDF"""
        if self.doc and 0 <= page_num < self.doc.page_count:
            page = self.doc.load_page(page_num)
            page.delete_annot(pdf_ann)
            logger.info(f"Đã xoá một Annotation ở trang {page_num}")
