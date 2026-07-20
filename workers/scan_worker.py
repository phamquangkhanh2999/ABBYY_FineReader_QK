from PySide6.QtCore import QThread, Signal
from models.scanner_settings import ScannerSettings
from models.scan_document import ScanDocument, ScanPage
from core.scanner_engine import ScannerEngine
from utils.logger import logger
import traceback
from PIL import Image

class ScanWorker(QThread):
    page_received = Signal(ScanPage)
    progress = Signal(str, int) # message, percentage
    finished = Signal(ScanDocument)
    error = Signal(str)

    def __init__(self, engine: ScannerEngine, settings: ScannerSettings):
        super().__init__()
        self.engine = engine
        self.settings = settings
        self.document = ScanDocument()
        self.is_cancelled = False

    def run(self):
        try:
            if not self.engine.connect(self.settings.device_id):
                self.error.emit("Không thể kết nối máy scan")
                return

            total_pages = self.settings.pages_to_scan
            current_page = 0
            
            while not self.is_cancelled:
                if total_pages != -1 and current_page >= total_pages:
                    break
                    
                current_page += 1
                self.progress.emit(f"Đang scan trang {current_page}...", int(current_page * 100 / (total_pages if total_pages > 0 else current_page+1)))
                
                image_path = self.engine.scan(self.settings)
                
                if not image_path:
                    # Hết giấy (đối với ADF) hoặc lỗi
                    break
                
                # Get image size
                img_size = (0, 0)
                try:
                    with Image.open(image_path) as img:
                        img_size = img.size
                except Exception:
                    pass

                scan_page = ScanPage(image_path, self.settings.dpi, img_size)
                self.document.add_page(scan_page)
                self.page_received.emit(scan_page)

            self.engine.disconnect()
            
            if not self.is_cancelled:
                self.progress.emit("Quá trình scan hoàn tất", 100)
                self.finished.emit(self.document)
                
        except Exception as e:
            logger.error(f"Lỗi khi scan trong worker: {e}\n{traceback.format_exc()}")
            self.error.emit(str(e))
            self.engine.disconnect()

    def cancel(self):
        self.is_cancelled = True
        self.engine.cancel()
