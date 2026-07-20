import fitz
from utils.logger import logger

class PDFTools:
    @staticmethod
    def merge_pdfs(input_paths: list, output_path: str):
        logger.info(f"Merging {len(input_paths)} files into {output_path}")
        result = fitz.open()
        for path in input_paths:
            with fitz.open(path) as doc:
                result.insert_pdf(doc)
        result.save(output_path)
        result.close()

    @staticmethod
    def split_pdf(input_path: str, output_dir: str):
        logger.info(f"Splitting PDF {input_path}")
        with fitz.open(input_path) as doc:
            for page_num in range(doc.page_count):
                new_doc = fitz.open()
                new_doc.insert_pdf(doc, from_page=page_num, to_page=page_num)
                out_path = f"{output_dir}/page_{page_num+1}.pdf"
                new_doc.save(out_path)
                new_doc.close()

    @staticmethod
    def delete_page(doc: fitz.Document, page_num: int):
        if doc and 0 <= page_num < doc.page_count:
            doc.delete_page(page_num)
            logger.info(f"Deleted page {page_num}")

    @staticmethod
    def rotate_page(doc: fitz.Document, page_num: int, angle: int):
        if doc and 0 <= page_num < doc.page_count:
            page = doc.load_page(page_num)
            page.set_rotation(angle)
            logger.info(f"Rotated page {page_num} to {angle} degrees")
