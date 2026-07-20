import fitz  # PyMuPDF
from utils.logger import logger
from .document_model import DocumentModel, Page, Paragraph, Run

class PDFAnalyzer:
    """
    Phân tích file PDF và chuyển đổi thành Editable Document Model (ABBYY Workflow Phase 8F.1)
    Lấy nguyên gốc các thông tin layout và text từ lớp chữ của PDF.
    """
    
    @staticmethod
    def analyze_file(pdf_path: str) -> DocumentModel:
        logger.info(f"PDFAnalyzer: Phân tích file {pdf_path}")
        document = DocumentModel(filename=pdf_path)
        
        try:
            doc = fitz.open(pdf_path)
            for page_num in range(doc.page_count):
                page = doc.load_page(page_num)
                page_model = PDFAnalyzer._analyze_page(page, page_num)
                document.pages.append(page_model)
                
            doc.close()
            return document
        except Exception as e:
            logger.error(f"Lỗi khi phân tích PDF: {e}")
            return document
            
    @staticmethod
    def _analyze_page(page: fitz.Page, page_num: int) -> Page:
        page_model = Page(
            number=page_num,
            width=page.rect.width,
            height=page.rect.height
        )
        
        data = page.get_text("dict")
        
        for block in data.get("blocks", []):
            # Bỏ qua các block không phải text (type 0 là text)
            if block.get("type", 1) != 0:
                continue
                
            paragraph = Paragraph(y=block.get("bbox", [0,0,0,0])[1])
            
            for line in block.get("lines", []):
                for span in line.get("spans", []):
                    text = span.get("text", "")
                    if not text.strip():
                        # Giữ khoảng trắng để hiển thị đúng
                        paragraph.runs.append(Run(text=text))
                        continue
                        
                    # Trích xuất font flags
                    flags = span.get("flags", 0)
                    is_bold = bool(flags & 16)
                    is_italic = bool(flags & 2)
                    
                    # Convert color int to hex
                    color_int = span.get("color", 0)
                    color_hex = f"#{color_int:06x}"
                    
                    run = Run(
                        text=text,
                        font_family=span.get("font", "Arial"),
                        font_size=span.get("size", 12.0),
                        bold=is_bold,
                        italic=is_italic,
                        color=color_hex,
                        x=span.get("bbox", [0,0,0,0])[0],
                        y=span.get("bbox", [0,0,0,0])[1]
                    )
                    paragraph.runs.append(run)
                    
            if paragraph.runs:
                # Tính toán indent cơ bản dựa vào run đầu tiên
                first_run = paragraph.runs[0]
                paragraph.indent = first_run.x
                page_model.paragraphs.append(paragraph)
                
        # Sort paragraphs theo Y để tránh lộn xộn
        page_model.paragraphs.sort(key=lambda p: p.y)
        
        return page_model
