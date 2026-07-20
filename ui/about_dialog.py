import PySide6
from PySide6.QtWidgets import QDialog, QVBoxLayout, QLabel, QPushButton, QHBoxLayout
from PySide6.QtCore import Qt
from config.version import APP_VERSION, BUILD_DATE
from config.app_config import APP_NAME, COMPANY_NAME
from config.settings import settings

class AboutDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle(f"About {APP_NAME}")
        self.setFixedSize(400, 450)
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignTop)

        # Tiêu đề
        title = QLabel(APP_NAME)
        title.setStyleSheet("font-size: 24px; font-weight: bold; color: #2c3e50;")
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)
        
        # Spacer
        layout.addSpacing(15)

        # Nội dung
        info_text = f"""
        <b>Version:</b> {APP_VERSION} (Build {BUILD_DATE})<br><br>
        <b>OCR Engine:</b> PaddleOCR<br>
        <b>PDF Engine:</b> PyMuPDF (fitz)<br>
        <b>Qt Framework:</b> PySide6 v{PySide6.__version__}<br><br>
        <b>Workspace:</b><br>{settings.get('workspace_path')}<br><br>
        <b>Copyright:</b> © 2026 {COMPANY_NAME}<br>
        <b>Website:</b> https://www.qksoft.com<br><br>
        <b>License:</b> Commercial Edition
        """
        
        lbl_info = QLabel(info_text)
        lbl_info.setWordWrap(True)
        lbl_info.setStyleSheet("font-size: 14px; line-height: 1.5;")
        layout.addWidget(lbl_info)
        
        layout.addStretch()

        # Nút Close
        btn_layout = QHBoxLayout()
        btn_close = QPushButton("Close")
        btn_close.setFixedWidth(100)
        btn_close.clicked.connect(self.accept)
        btn_layout.addStretch()
        btn_layout.addWidget(btn_close)
        btn_layout.addStretch()
        
        layout.addLayout(btn_layout)
        self.setLayout(layout)
