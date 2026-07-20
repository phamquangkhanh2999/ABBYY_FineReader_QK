import fitz
from PySide6.QtGui import QImage, QPixmap
from utils.logger import logger

class PDFRenderer:
    @staticmethod
    def render_page(doc: fitz.Document, page_num: int, zoom: float = 1.0) -> QPixmap:
        """
        Render trang PDF thành QPixmap sử dụng ma trận phân giải (zoom)
        """
        if not doc or page_num < 0 or page_num >= doc.page_count:
            return QPixmap()

        try:
            page = doc.load_page(page_num)
            
            # Cấu hình độ phân giải (zoom = 1.0 => dpi = 72)
            # Zoom = 2.0 cho ảnh sắc nét hơn (144 dpi)
            mat = fitz.Matrix(zoom, zoom)
            pix = page.get_pixmap(matrix=mat, alpha=False)
            
            # Chuyển đổi từ fitz.Pixmap sang QImage
            fmt = QImage.Format_RGB888 if pix.n == 3 else QImage.Format_RGBA8888
            qimg = QImage(pix.samples, pix.width, pix.height, pix.stride, fmt)
            
            return QPixmap.fromImage(qimg)
        except Exception as e:
            logger.error(f"Lỗi render trang {page_num}: {e}")
            return QPixmap()
