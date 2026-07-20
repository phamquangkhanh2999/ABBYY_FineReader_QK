import docx
from models.normalized_document import NormalizedDocument, NormalizedPage, NormalizedBlock
from utils.logger import logger
import os

class DocxExtractor:
    @staticmethod
    def extract(filepath: str) -> NormalizedDocument:
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"DOCX file not found: {filepath}")
            
        logger.info(f"DOCX Extractor: Đang trích xuất từ {filepath}")
        doc = NormalizedDocument(source_type="docx")
        
        # Word documents don't have a strict concept of "pages" at the text extraction level
        # We will treat the whole document as page 1, or split loosely.
        norm_page = NormalizedPage(page_number=1)
        
        word_doc = docx.Document(filepath)
        for para in word_doc.paragraphs:
            text = para.text.strip()
            if text:
                norm_page.add_block(NormalizedBlock(text=text, page_num=1))
                
        doc.add_page(norm_page)
        
        return doc
