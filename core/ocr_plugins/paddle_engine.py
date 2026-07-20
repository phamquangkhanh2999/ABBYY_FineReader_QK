import os
import numpy as np
from models.document import DocumentPage
from models.ocr_block import OCRBlock
from utils.logger import logger
from .base_engine import BaseOCREngine

# Tắt thư viện tăng tốc OneDNN/MKLDNN của PaddlePaddle
os.environ["FLAGS_use_mkldnn"] = "0"
os.environ["FLAGS_use_onednn"] = "0"

try:
    from paddleocr import PaddleOCR
    PADDLE_AVAILABLE = True
except ModuleNotFoundError:
    PADDLE_AVAILABLE = False
    logger.warning("Thư viện paddleocr chưa được cài đặt. Tính năng OCR sẽ bị vô hiệu hóa.")

class PaddleOCREngine(BaseOCREngine):
    def __init__(self):
        self.engines = {}
        if not PADDLE_AVAILABLE:
            raise RuntimeError("PaddleOCR module is not installed. Please install it with 'pip install paddleocr'.")

    def name(self) -> str:
        return "PaddleOCR"

    def get_engine(self, lang: str):
        if lang not in self.engines:
            logger.info(f"Khởi tạo PaddleOCR model cho ngôn ngữ: {lang}")
            paddle_lang = 'vi' if lang.lower() == 'vietnamese' else 'en'
            try:
                self.engines[lang] = PaddleOCR(
                    use_angle_cls=True, 
                    lang=paddle_lang
                )
            except Exception as e:
                logger.error(f"Lỗi khởi tạo PaddleOCR (có thể thiếu paddlepaddle): {e}")
                raise RuntimeError(f"Không thể khởi tạo Engine AI (lỗi runtime). Chi tiết: {e}")
        return self.engines[lang]

    def recognize(self, image: np.ndarray, lang: str = 'vi') -> DocumentPage:
        logger.info(f"PaddleOCR: Bắt đầu nhận diện (ngôn ngữ: {lang})")
        engine = self.get_engine(lang)
        
        try:
            results = engine.ocr(image)
        except Exception as e:
            logger.error(f"OCR inference lỗi: {e}")
            raise RuntimeError(f"OCR process failed: {e}")
        
        page = DocumentPage(page_number=1)
        if not results or results[0] is None:
            logger.warning("PaddleOCR: Không tìm thấy text trong ảnh.")
            return page

        for line in results[0]:
            bbox_points = line[0]
            text_info = line[1]
            text = text_info[0]
            confidence = text_info[1]
            
            xs = [p[0] for p in bbox_points]
            ys = [p[1] for p in bbox_points]
            x, y = min(xs), min(ys)
            w, h = max(xs) - x, max(ys) - y
            
            block = OCRBlock(text=text, confidence=confidence, bbox=[x, y, w, h])
            page.add_block(block)
            
        logger.info(f"PaddleOCR: Hoàn thành, tìm thấy {len(page.blocks)} blocks.")
        return page
