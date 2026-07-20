from models.normalized_document import NormalizedDocument
from models.compare_result import CompareResult
from core.text_diff import TextDiff
from core.layout_compare import LayoutComparator
from extractors.pdf_extractor import PDFExtractor
from extractors.docx_extractor import DocxExtractor
from extractors.ocr_extractor import OCRExtractor
from utils.logger import logger

class CompareEngine:
    @staticmethod
    def load_document(filepath: str) -> NormalizedDocument:
        logger.info(f"CompareEngine: Loading document {filepath}")
        ext = filepath.lower().split('.')[-1]
        
        if ext == 'pdf':
            return PDFExtractor.extract(filepath)
        elif ext in ['docx', 'doc']:
            return DocxExtractor.extract(filepath)
        else:
            raise ValueError(f"Không hỗ trợ so sánh định dạng: {ext}")

    @staticmethod
    def compare(filepath_1: str, filepath_2: str) -> CompareResult:
        doc1 = CompareEngine.load_document(filepath_1)
        doc2 = CompareEngine.load_document(filepath_2)
        
        # Phase 5: Focus on Text Compare
        return TextDiff.compare(doc1, doc2)
