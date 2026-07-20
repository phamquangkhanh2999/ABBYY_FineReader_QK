import traceback
import numpy as np
from typing import List, Dict, Any
from models.document import DocumentPage
from .base_engine import BaseOCREngine
from utils.logger import logger

class EasyOCREngine(BaseOCREngine):
    def __init__(self):
        try:
            import easyocr
            # Khởi tạo EasyOCR reader
            # Ngôn ngữ mặc định: vi, en. Dùng CPU (gpu=False) để tương thích rộng
            logger.info("Đang khởi tạo EasyOCREngine...")
            self.reader = easyocr.Reader(['vi', 'en'], gpu=False)
            logger.info("Khởi tạo EasyOCREngine thành công.")
        except Exception as e:
            logger.error(f"Lỗi khởi tạo EasyOCR: {e}")
            raise RuntimeError(f"Không thể khởi tạo EasyOCR. Cần cài đặt thư viện easyocr. Chi tiết: {e}")

    def name(self) -> str:
        return "EasyOCR"

    def recognize(self, image: np.ndarray, lang: str = "vi") -> DocumentPage:
        try:
            from models.document import DocumentPage
            from models.ocr_block import OCRBlock
            
            logger.info("EasyOCR bắt đầu nhận diện...")
            # Truyền mảng ảnh vào
            result = self.reader.readtext(image)
            
            page = DocumentPage(page_number=1)
            for box, text, confidence in result:
                # box trong easyocr là 4 điểm [[x1, y1], [x2, y2], [x3, y3], [x4, y4]]
                xs = [p[0] for p in box]
                ys = [p[1] for p in box]
                x, y = min(xs), min(ys)
                w, h = max(xs) - x, max(ys) - y
                
                block = OCRBlock(text=text, confidence=confidence, bbox=[x, y, w, h])
                page.add_block(block)
            
            logger.info(f"EasyOCR hoàn thành. Tách được {len(page.blocks)} khối chữ.")
            return page
        except Exception as e:
            logger.error(f"EasyOCR nhận diện thất bại: {e}")
            logger.error(traceback.format_exc())
            raise RuntimeError(f"OCR process failed: {e}")
