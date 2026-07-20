from PySide6.QtCore import QThread, Signal
from core.pdf_engine import PDFEngine
from core.pdf_renderer import PDFRenderer
from utils.logger import logger
import traceback

class PDFOpenWorker(QThread):
    finished = Signal(bool, str) # success, message
    
    def __init__(self, engine: PDFEngine, filepath: str):
        super().__init__()
        self.engine = engine
        self.filepath = filepath

    def run(self):
        try:
            self.engine.open_pdf(self.filepath)
            self.finished.emit(True, "Mở PDF thành công")
        except Exception as e:
            logger.error(f"Lỗi khi mở PDF ở worker: {e}\n{traceback.format_exc()}")
            self.finished.emit(False, str(e))
