from PySide6.QtWidgets import QSplashScreen
from PySide6.QtGui import QPixmap, QColor
from PySide6.QtCore import Qt

class AppSplashScreen(QSplashScreen):
    def __init__(self, image_path: str = None):
        # Nếu chưa có ảnh logo/splash đẹp, tạo một ảnh tạm
        if image_path:
            pixmap = QPixmap(image_path)
        else:
            pixmap = QPixmap(500, 300)
            pixmap.fill(QColor(40, 44, 52)) # Dark theme background
            
        super().__init__(pixmap)
        self.setWindowFlag(Qt.WindowStaysOnTopHint)
        
    def show_message(self, message: str):
        self.showMessage(
            message,
            Qt.AlignBottom | Qt.AlignCenter,
            QColor(255, 255, 255)
        )
        self.repaint() # Đảm bảo update UI ngay lập tức
