import os
import numpy as np
from models.document import DocumentPage
from models.ocr_block import OCRBlock
from utils.logger import logger
from .base_engine import BaseOCREngine

try:
    from rapidocr_onnxruntime import RapidOCR
    RAPID_AVAILABLE = True
except ModuleNotFoundError:
    RAPID_AVAILABLE = False
    logger.warning("Thư viện rapidocr-onnxruntime chưa được cài đặt.")

class RapidOCREngine(BaseOCREngine):
    def __init__(self):
        if not RAPID_AVAILABLE:
            raise RuntimeError("RapidOCR module is not installed. Please install it with 'pip install rapidocr-onnxruntime'.")
        self.engine = RapidOCR()
        logger.info("Đã khởi tạo RapidOCR (ONNXRuntime) siêu nhẹ cho máy yếu.")

    def name(self) -> str:
        return "RapidOCR"

    def recognize(self, image: np.ndarray, lang: str = 'vi') -> DocumentPage:
        logger.info(f"RapidOCR: Bắt đầu nhận diện.")
        
        try:
            results, _ = self.engine(image)
        except Exception as e:
            logger.error(f"OCR inference lỗi: {e}")
            raise RuntimeError(f"OCR process failed: {e}")
        
        page = DocumentPage(page_number=1)
        if not results:
            logger.warning("RapidOCR: Không tìm thấy text trong ảnh.")
            return page

        for line in results:
            bbox_points = line[0]
            text = line[1]
            confidence = line[2]
            
            # Tính toán x, y, w, h
            xs = [p[0] for p in bbox_points]
            ys = [p[1] for p in bbox_points]
            x, y = min(xs), min(ys)
            w, h = max(xs) - x, max(ys) - y
            
            block = OCRBlock(text=text, confidence=float(confidence), bbox=[x, y, w, h])
            page.add_block(block)
            
        logger.info(f"RapidOCR: Hoàn thành, tìm thấy {len(page.blocks)} blocks.")
        return page
