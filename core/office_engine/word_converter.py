import win32com.client
import os
from utils.logger import logger

class WordConverter:
    """
    Sử dụng Microsoft Word Native Engine (PDF Reflow) 
    để convert PDF sang DOCX giữ nguyên 100% layout.
    """
    def convert_pdf_to_docx(self, pdf_path: str, output_path: str) -> bool:
        if not os.path.exists(pdf_path):
            logger.error(f"File PDF không tồn tại: {pdf_path}")
            return False
            
        # Đường dẫn phải là absolute để MS Word hiểu
        pdf_abs = os.path.abspath(pdf_path)
        out_abs = os.path.abspath(output_path)
        
        word = None
        try:
            logger.info(f"Đang gọi MS Word để convert: {pdf_abs}")
            word = win32com.client.Dispatch("Word.Application")
            word.Visible = False
            word.DisplayAlerts = False # Tắt các cảnh báo chuyển đổi PDF của Word
            
            # Mở file PDF (Word sẽ tự động convert ngầm qua PDF Reflow)
            doc = word.Documents.Open(pdf_abs, ConfirmConversions=False)
            
            # Lưu thành DOCX (FileFormat 16 = wdFormatDocumentDefault)
            doc.SaveAs(out_abs, FileFormat=16)
            doc.Close()
            
            logger.info(f"Convert thành công: {out_abs}")
            return True
            
        except Exception as e:
            logger.error(f"Lỗi khi convert qua MS Word: {e}")
            return False
            
        finally:
            if word:
                word.Quit()
