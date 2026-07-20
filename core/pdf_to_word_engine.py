import fitz
from utils.logger import logger

class PDFToWordEngine:
    @staticmethod
    def extract_html(pdf_path: str) -> str:
        """
        Đọc file PDF, trích xuất văn bản từ các trang và chuyển thành dạng HTML đơn giản.
        Các đoạn văn được sắp xếp từ trên xuống dưới, hỗ trợ xuống dòng.
        """
        html_content = ""
        try:
            doc = fitz.open(pdf_path)
            for page_num in range(doc.page_count):
                page = doc.load_page(page_num)
                blocks = page.get_text("blocks")
                
                # Lọc các block là Text (type == 0)
                text_blocks = [b for b in blocks if b[6] == 0]
                
                # Sắp xếp từ trên xuống dưới (y0), sau đó trái qua phải (x0)
                text_blocks.sort(key=lambda b: (b[1], b[0]))
                
                for b in text_blocks:
                    text = b[4].strip()
                    if text:
                        # Thay thế \n thành <br> hoặc chỉ dùng đoạn văn
                        text_html = text.replace('\n', '<br>')
                        html_content += f"<p style='margin-bottom: 10px;'>{text_html}</p>\n"
                        
            doc.close()
            logger.info(f"Đã chuyển đổi thành công file: {pdf_path}")
        except Exception as e:
            logger.error(f"Lỗi khi trích xuất PDF: {e}")
            
        return html_content
