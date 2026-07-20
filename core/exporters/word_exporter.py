import docx
from PySide6.QtGui import QTextDocument
from models.document import DocumentText
from utils.logger import logger
import traceback

class WordExporter:
    @staticmethod
    def export_to_docx(document: DocumentText, output_path: str) -> bool:
        """
        Xuất toàn bộ DocumentText ra file Word (.docx).
        Giữ nguyên thứ tự dòng dựa vào toạ độ Y của từng khối văn bản.
        """
        try:
            doc = docx.Document()
            for i, page in enumerate(document.pages):
                if i > 0: doc.add_page_break()
                sorted_blocks = sorted(page.blocks, key=lambda b: b.bbox[1])
                for block in sorted_blocks: doc.add_paragraph(block.text)
            doc.save(output_path)
            return True
        except Exception: return False
        
    @staticmethod
    def export_from_document(document: QTextDocument, output_path: str) -> bool:
        """
        Xuất nội dung từ QTextDocument ra file Word (.docx).
        """
        try:
            doc = docx.Document()
            
            # Đọc từng block (đoạn văn) từ QTextDocument
            block = document.begin()
            while block.isValid():
                text = block.text()
                if text.strip():
                    p = doc.add_paragraph(text)
                block = block.next()
                
            doc.save(output_path)
            logger.info(f"Lưu Word thành công tại: {output_path}")
            return True
        except Exception as e:
            logger.error(f"Lỗi khi lưu Word: {e}")
            logger.error(traceback.format_exc())
            return False
