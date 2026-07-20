from PySide6.QtCore import QThread, Signal
import traceback
from utils.logger import logger
from core.image_processor import ImageProcessor
from models.document import DocumentPage
from config.settings import settings
from core.ocr_plugins.plugin_manager import OCRPluginManager

class OCRWorker(QThread):
    finished = Signal(DocumentPage)
    error = Signal(str)
    progress = Signal(str)

    def __init__(self, image_path: str, lang: str = 'vi', parent=None):
        super().__init__(parent)
        self.image_path = image_path
        self.lang = lang
        engine_name = settings.get("ocr_engine", "auto")
        logger.info(f"Khởi tạo OCRWorker với engine: {engine_name}")
        self.engine = OCRPluginManager.get_engine(engine_name)

    def run(self):
        try:
            self.progress.emit("Đang tiền xử lý ảnh (OpenCV)...")
            img = ImageProcessor.process(self.image_path)
            
            self.progress.emit("Đang nhận diện văn bản (PaddleOCR)...")
            page_result = self.engine.recognize(img, self.lang)
            
            self.progress.emit("Hoàn thành!")
            self.finished.emit(page_result)
        except Exception as e:
            logger.error(f"OCRWorker Error: {str(e)}\n{traceback.format_exc()}")
            self.error.emit(str(e))
