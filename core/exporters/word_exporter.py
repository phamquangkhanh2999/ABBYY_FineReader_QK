from dataclasses import dataclass
import docx
from PySide6.QtGui import QTextDocument
from models.document import DocumentText
from utils.logger import logger
import traceback

@dataclass
class DocxValidationResult:
    valid: bool
    risk_score: int
    drawing_count: int
    textbox_count: int
    message: str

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
    def export_from_document(document: QTextDocument, output_path: str, remove_duplicate_runs: bool = True) -> bool:
        """
        Xuất nội dung từ QTextDocument ra file Word (.docx).
        """
        try:
            doc = docx.Document()
            
            # Đọc từng block (đoạn văn) từ QTextDocument
            block = document.begin()
            
            prev_text = None
            
            while block.isValid():
                text = block.text().strip()
                if text:
                    if remove_duplicate_runs and text == prev_text:
                        # Bỏ qua dòng trùng lặp liền kề
                        pass
                    else:
                        p = doc.add_paragraph(text)
                        prev_text = text
                block = block.next()
                
            doc.save(output_path)
            logger.info(f"Lưu Word thành công tại: {output_path}")
            return True
        except Exception as e:
            logger.error(f"Lỗi khi lưu Word: {e}")
            logger.error(traceback.format_exc())
            return False

    @staticmethod
    def validate_docx(file_path: str) -> DocxValidationResult:
        """
        Phân tích DOCX để tính điểm rủi ro (Risk Score) do xuất hiện quá nhiều Text Box chồng chéo.
        """
        try:
            doc = docx.Document(file_path)
            
            # Đếm số lượng drawing và textbox bằng XPath
            drawings = len(doc.element.xpath('//w:drawing'))
            textboxes = len(doc.element.xpath('//v:textbox')) + len(doc.element.xpath('//w:txbxContent'))
            
            risk_score = 0
            if drawings > 20:
                risk_score += 40
            if textboxes > 20:
                risk_score += 40
                
            is_valid = risk_score < 60
            
            message = "Document looks good."
            if not is_valid:
                message = f"Phát hiện rủi ro layout! Có {drawings} hình vẽ và {textboxes} text boxes.\nKhuyên dùng chế độ Word Clean Text để tránh lỗi bóng chữ."
                
            return DocxValidationResult(
                valid=is_valid,
                risk_score=risk_score,
                drawing_count=drawings,
                textbox_count=textboxes,
                message=message
            )
        except Exception as e:
            logger.error(f"Lỗi khi validate DOCX: {e}")
            return DocxValidationResult(True, 0, 0, 0, "Could not validate document.")
