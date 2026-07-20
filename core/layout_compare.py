from models.normalized_document import NormalizedDocument
from models.compare_result import CompareResult
from utils.logger import logger

class LayoutComparator:
    @staticmethod
    def compare_blocks(doc1: NormalizedDocument, doc2: NormalizedDocument) -> CompareResult:
        logger.info("LayoutComparator: Chuẩn bị so sánh Layout (Bounding Box)")
        # Interface chuẩn bị cho việc so sánh layout ở Phase 6
        result = CompareResult()
        return result
