from PySide6.QtWidgets import QWidget, QVBoxLayout, QListWidget, QListWidgetItem, QLabel
from PySide6.QtCore import Qt, QSize
from PySide6.QtGui import QIcon, QPixmap
from workers.thumbnail_worker import ThumbnailWorker
from utils.logger import logger

class ThumbnailPanel(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.engine = None
        self.setup_ui()
        self.worker = None

    def setup_ui(self):
        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(0, 0, 0, 0)
        
        self.list_widget = QListWidget(self)
        self.list_widget.setIconSize(QSize(120, 160))
        self.list_widget.setResizeMode(QListWidget.Adjust)
        self.list_widget.setViewMode(QListWidget.IconMode)
        self.list_widget.setMovement(QListWidget.Static)
        self.list_widget.setSpacing(10)
        
        self.layout.addWidget(self.list_widget)

    def set_engine(self, engine):
        self.engine = engine
        
    def load_thumbnails(self, page_count: int):
        self.list_widget.clear()
        
        # Thêm placeholder cho tất cả trang
        for i in range(page_count):
            item = QListWidgetItem()
            item.setText(f"Page {i+1}")
            item.setTextAlignment(Qt.AlignCenter)
            item.setSizeHint(QSize(140, 200))
            self.list_widget.addItem(item)
            
        # Demo lazy load: chỉ load 10 trang đầu. Trong thực tế sẽ bắt sự kiện scroll của QListWidget
        self.request_thumbnails(list(range(min(10, page_count))))

    def request_thumbnails(self, pages: list):
        if not self.engine: return
        
        self.worker = ThumbnailWorker(self.engine, pages, zoom=0.2)
        self.worker.thumbnail_ready.connect(self.on_thumbnail_ready)
        self.worker.start()

    def on_thumbnail_ready(self, page_num, pixmap):
        item = self.list_widget.item(page_num)
        if item:
            item.setIcon(QIcon(pixmap))
