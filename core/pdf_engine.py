import fitz  # PyMuPDF
from utils.logger import logger
import os

class PDFEngine:
    def __init__(self):
        self.doc = None
        self.filepath = ""

    def open_pdf(self, path: str):
        if not os.path.exists(path):
            raise FileNotFoundError("Không tìm thấy file PDF")
        
        # Nếu đang mở file cũ có password, close lại trước.
        self.close_pdf()
        
        logger.info(f"Mở PDF: {path}")
        self.doc = fitz.open(path)
        self.filepath = path
        
        if self.doc.needs_pass:
            logger.warning(f"File PDF yêu cầu mật khẩu: {path}")
            # Ở UI sẽ cần popup hỏi mật khẩu, hàm này nên raise exception hoặc xử lý khác

    def get_page_count(self) -> int:
        if self.doc:
            return self.doc.page_count
        return 0

    def get_page_size(self, page_num: int):
        if self.doc and 0 <= page_num < self.doc.page_count:
            page = self.doc.load_page(page_num)
            return page.rect.width, page.rect.height
        return 0, 0

    def extract_text(self, page_num: int) -> str:
        if self.doc and 0 <= page_num < self.doc.page_count:
            return self.doc.load_page(page_num).get_text()
        return ""

    def save_pdf(self, output_path: str):
        if self.doc:
            self.doc.save(output_path)
            logger.info(f"Đã lưu PDF tại: {output_path}")

    def close_pdf(self):
        if self.doc:
            self.doc.close()
            self.doc = None
            logger.info("Đã đóng tài liệu PDF")
