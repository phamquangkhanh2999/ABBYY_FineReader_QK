from models.normalized_document import NormalizedDocument, NormalizedPage, NormalizedBlock
from models.document import DocumentText
from utils.logger import logger

class OCRExtractor:
    @staticmethod
    def extract(document_text: DocumentText) -> NormalizedDocument:
        logger.info("OCR Extractor: Đang trích xuất từ DocumentText (OCR Result)")
        doc = NormalizedDocument(source_type="ocr")
        
        for ocr_page in document_text.pages:
            norm_page = NormalizedPage(page_number=ocr_page.page_number)
            
            for block in ocr_page.blocks:
                text = block.text.strip()
                if text:
                    norm_page.add_block(NormalizedBlock(text=text, bbox=block.bbox, page_num=ocr_page.page_number))
                    
            doc.add_page(norm_page)
            
        return doc
