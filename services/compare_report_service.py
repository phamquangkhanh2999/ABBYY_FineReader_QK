from models.compare_result import CompareResult
from utils.logger import logger

class CompareReportService:
    @staticmethod
    def export_html(result: CompareResult, output_path: str):
        logger.info(f"Xuất báo cáo Compare ra HTML: {output_path}")
        # Skeleton
        pass

    @staticmethod
    def export_pdf(result: CompareResult, output_path: str):
        logger.info(f"Xuất báo cáo Compare ra PDF: {output_path}")
        # Skeleton
        pass
