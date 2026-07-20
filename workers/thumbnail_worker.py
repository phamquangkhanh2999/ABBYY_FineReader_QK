from PySide6.QtCore import QThread, Signal
from PySide6.QtGui import QPixmap
from core.pdf_engine import PDFEngine
from core.pdf_renderer import PDFRenderer
from utils.logger import logger
import traceback

class ThumbnailWorker(QThread):
    thumbnail_ready = Signal(int, QPixmap) # page_num, pixmap
    
    def __init__(self, engine: PDFEngine, pages_to_load: list, zoom: float = 0.2):
        super().__init__()
        self.engine = engine
        self.pages_to_load = pages_to_load
        self.zoom = zoom

    def run(self):
        try:
            for page_num in self.pages_to_load:
                pixmap = PDFRenderer.render_page(self.engine.doc, page_num, self.zoom)
                if not pixmap.isNull():
                    self.thumbnail_ready.emit(page_num, pixmap)
        except Exception as e:
            logger.error(f"Lỗi render thumbnail: {e}\n{traceback.format_exc()}")
