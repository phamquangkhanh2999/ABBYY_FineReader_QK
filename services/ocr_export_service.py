from models.document import DocumentText
from utils.logger import logger

class OCRExportService:
    @staticmethod
    def export_to_txt(document: DocumentText, output_path: str):
        logger.info(f"Đang xuất kết quả OCR ra file TXT: {output_path}")
        with open(output_path, 'w', encoding='utf-8') as f:
            for page in document.pages:
                f.write(f"--- Page {page.page_number} ---\n")
                for block in page.blocks:
                    f.write(f"{block.text}\n")
        logger.info("Xuất TXT hoàn tất.")

    @staticmethod
    def export_to_pdf_searchable(document: DocumentText, original_pdf_path: str, output_path: str):
        # Implementation details for Phase 3/4
        logger.info(f"Đang tạo Searchable PDF: {output_path}")
        pass

    @staticmethod
    def export_to_docx(document: DocumentText, output_path: str):
        # Implementation details for Phase 3/4
        logger.info(f"Đang xuất DOCX: {output_path}")
        pass
