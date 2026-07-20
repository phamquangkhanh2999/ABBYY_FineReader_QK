import fitz
from models.normalized_document import NormalizedDocument, NormalizedPage, NormalizedBlock
from utils.logger import logger
import os

class PDFExtractor:
    @staticmethod
    def extract(filepath: str) -> NormalizedDocument:
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"PDF file not found: {filepath}")
            
        logger.info(f"PDF Extractor: Đang trích xuất từ {filepath}")
        doc = NormalizedDocument(source_type="pdf")
        
        with fitz.open(filepath) as pdf:
            for page_num in range(pdf.page_count):
                pdf_page = pdf.load_page(page_num)
                norm_page = NormalizedPage(page_number=page_num + 1)
                
                # Lấy text theo block để giữ layout và bounding box
                blocks = pdf_page.get_text("blocks")
                for b in blocks:
                    # block format: (x0, y0, x1, y1, "text", block_no, block_type)
                    text = b[4].strip()
                    if text:
                        bbox = [b[0], b[1], b[2] - b[0], b[3] - b[1]]
                        norm_page.add_block(NormalizedBlock(text=text, bbox=bbox, page_num=page_num + 1))
                        
                doc.add_page(norm_page)
                
        return doc
