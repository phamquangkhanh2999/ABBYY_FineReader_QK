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
            
        # Đường dẫn phải là absolute và dùng backslash cho MS Word
        pdf_abs = os.path.abspath(pdf_path).replace('/', '\\')
        out_abs = os.path.abspath(output_path).replace('/', '\\')
        
        # Đảm bảo thư mục đầu ra tồn tại
        out_dir = os.path.dirname(out_abs)
        if not os.path.exists(out_dir):
            os.makedirs(out_dir)
        
        word = None
        doc = None
        try:
            logger.info(f"Đang gọi MS Word để convert: {pdf_abs}")
            word = win32com.client.Dispatch("Word.Application")
            word.Visible = False
            word.DisplayAlerts = 0 # Tắt các cảnh báo chuyển đổi PDF của Word
            
            # Mở file PDF (Word sẽ tự động convert ngầm qua PDF Reflow)
            doc = word.Documents.Open(pdf_abs, ConfirmConversions=False)
            
            # Lưu thành DOCX (FileFormat 16 = wdFormatDocumentDefault)
            doc.SaveAs2(out_abs, FileFormat=16)
            
            logger.info(f"Convert thành công: {out_abs}")
            return True
            
        except Exception as e:
            logger.error(f"Lỗi khi convert qua MS Word: {e}")
            import traceback
            logger.error(traceback.format_exc())
            return False
            
        finally:
            if doc:
                try:
                    doc.Close(SaveChanges=0)
                except:
                    pass
            if word:
                try:
                    word.Quit()
                except:
                    pass
