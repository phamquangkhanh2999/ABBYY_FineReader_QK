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
                
        if name == "rapidocr":
            try:
                from .rapidocr_engine import RapidOCREngine
                return RapidOCREngine()
            except Exception as e:
                logger.error(f"Không thể khởi tạo RapidOCR: {e}")
                raise RuntimeError(f"OCR Engine RapidOCR unavailable. Reason: {e}")
                
        if name == "auto":
            try:
                logger.info("Chế độ AUTO: Đang thử khởi tạo PaddleOCR...")
                from .paddle_engine import PaddleOCREngine
                # Khởi tạo thử xem có crash không (do thiếu paddlepaddle)
                engine = PaddleOCREngine()
                logger.info("Khởi tạo PaddleOCR thành công.")
                return engine
            except Exception as e:
                logger.warning(f"PaddleOCR không khả dụng ({e}). Đang thử RapidOCR (dành cho máy yếu)...")
                try:
                    from .rapidocr_engine import RapidOCREngine
                    engine = RapidOCREngine()
                    logger.info("Khởi tạo Fallback RapidOCR thành công.")
                    return engine
                except Exception as ex:
                    logger.warning(f"RapidOCR không khả dụng ({ex}). Chuyển hướng Fallback cuối cùng sang EasyOCR...")
                    try:
                        from .easyocr_engine import EasyOCREngine
                        engine = EasyOCREngine()
                        logger.info("Khởi tạo Fallback EasyOCR thành công.")
                        return engine
                    except Exception as ex2:
                        raise RuntimeError(f"Auto Fallback thất bại toàn tập. Paddle lỗi: {e}. RapidOCR lỗi: {ex}. EasyOCR lỗi: {ex2}")

        # Default fallback
        logger.warning(f"Unknown engine '{name}', falling back to auto.")
        return cls.get_engine("auto")
