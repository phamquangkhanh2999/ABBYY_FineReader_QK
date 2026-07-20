from utils.logger import logger
from .base_engine import BaseOCREngine

class OCRPluginManager:
    _engines = {}

    @classmethod
    def register(cls, name: str, engine_cls):
        cls._engines[name] = engine_cls

    @classmethod
    def get_engine(cls, name: str) -> BaseOCREngine:
        if name == "paddle":
            try:
                from .paddle_engine import PaddleOCREngine
                return PaddleOCREngine()
            except Exception as e:
                logger.error(f"Không thể khởi tạo PaddleEngine: {e}")
                raise RuntimeError(f"OCR Engine PaddleOCR unavailable. Reason: {e}")
                
        if name == "easyocr":
            try:
                from .easyocr_engine import EasyOCREngine
                return EasyOCREngine()
            except Exception as e:
                logger.error(f"Không thể khởi tạo EasyOCR: {e}")
                raise RuntimeError(f"OCR Engine EasyOCR unavailable. Reason: {e}")
                
        if name == "auto":
            try:
                logger.info("Chế độ AUTO: Đang thử khởi tạo PaddleOCR...")
                from .paddle_engine import PaddleOCREngine
                # Khởi tạo thử xem có crash không (do thiếu paddlepaddle)
                engine = PaddleOCREngine()
                logger.info("Khởi tạo PaddleOCR thành công.")
                return engine
            except Exception as e:
                logger.warning(f"PaddleOCR không khả dụng ({e}). Chuyển hướng Fallback sang EasyOCR...")
                try:
                    from .easyocr_engine import EasyOCREngine
                    engine = EasyOCREngine()
                    logger.info("Khởi tạo Fallback EasyOCR thành công.")
                    return engine
                except Exception as ex:
                    raise RuntimeError(f"Auto Fallback thất bại. Không Engine nào hoạt động. Paddle lỗi: {e}. EasyOCR lỗi: {ex}")

        # Default fallback
        logger.warning(f"Unknown engine '{name}', falling back to auto.")
        return cls.get_engine("auto")
