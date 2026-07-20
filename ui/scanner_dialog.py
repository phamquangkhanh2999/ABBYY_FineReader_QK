from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel, QComboBox, 
    QSpinBox, QPushButton, QProgressBar, QMessageBox
)
from PySide6.QtCore import Qt, Signal
from models.scanner_settings import ScannerSettings
from models.scan_document import ScanDocument
from core.mock_scanner import MockScanner
from workers.scan_worker import ScanWorker

class ScannerDialog(QDialog):
    scan_completed = Signal(ScanDocument)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Scanner Setup")
        self.resize(500, 400)
        self.engine = MockScanner() # Sử dụng Mock cho mục đích phát triển
        self.setup_ui()
        self.load_devices()

    def setup_ui(self):
        self.layout = QVBoxLayout(self)

        # Device Selection
        dev_layout = QHBoxLayout()
        dev_layout.addWidget(QLabel("Scanner Device:"))
        self.cb_device = QComboBox()
        dev_layout.addWidget(self.cb_device)
        self.layout.addLayout(dev_layout)

        # DPI
        dpi_layout = QHBoxLayout()
        dpi_layout.addWidget(QLabel("DPI:"))
        self.cb_dpi = QComboBox()
        self.cb_dpi.addItems(["150", "300", "600"])
        self.cb_dpi.setCurrentText("300")
        dpi_layout.addWidget(self.cb_dpi)
        self.layout.addLayout(dpi_layout)

        # Color Mode
        color_layout = QHBoxLayout()
        color_layout.addWidget(QLabel("Color Mode:"))
        self.cb_color = QComboBox()
        self.cb_color.addItems(["Color", "Grayscale", "BlackAndWhite"])
        color_layout.addWidget(self.cb_color)
        self.layout.addLayout(color_layout)

        # Pages
        page_layout = QHBoxLayout()
        page_layout.addWidget(QLabel("Pages to Scan:"))
        self.spin_pages = QSpinBox()
        self.spin_pages.setRange(-1, 1000)
        self.spin_pages.setValue(1)
        self.spin_pages.setSpecialValueText("All (ADF)")
        page_layout.addWidget(self.spin_pages)
        self.layout.addLayout(page_layout)

        # Progress
        self.lbl_progress = QLabel("Sẵn sàng")
        self.layout.addWidget(self.lbl_progress)
        self.progress_bar = QProgressBar()
        self.progress_bar.setRange(0, 100)
        self.progress_bar.setValue(0)
        self.layout.addWidget(self.progress_bar)

        # Buttons
        btn_layout = QHBoxLayout()
        self.btn_scan = QPushButton("Scan")
        self.btn_scan.clicked.connect(self.on_scan)
        self.btn_cancel = QPushButton("Cancel / Close")
        self.btn_cancel.clicked.connect(self.on_cancel)
        
        btn_layout.addStretch()
        btn_layout.addWidget(self.btn_cancel)
        btn_layout.addWidget(self.btn_scan)
        self.layout.addLayout(btn_layout)

    def load_devices(self):
        devices = self.engine.get_devices()
        if not devices:
            self.cb_device.addItem("No scanner detected")
            self.btn_scan.setEnabled(False)
        else:
            self.cb_device.addItems(devices)

    def on_scan(self):
        settings = ScannerSettings(
            device_id=self.cb_device.currentText(),
            dpi=int(self.cb_dpi.currentText()),
            color_mode=self.cb_color.currentText(),
            pages_to_scan=self.spin_pages.value()
        )
        
        self.btn_scan.setEnabled(False)
        self.progress_bar.setValue(0)
        
        self.worker = ScanWorker(self.engine, settings)
        self.worker.progress.connect(self.on_progress)
        self.worker.page_received.connect(self.on_page_received)
        self.worker.finished.connect(self.on_scan_finished)
        self.worker.error.connect(self.on_error)
        
        self.worker.start()

    def on_progress(self, msg, value):
        self.lbl_progress.setText(msg)
        self.progress_bar.setValue(value)

    def on_page_received(self, page):
        # Update preview in real-time if needed
        self.lbl_progress.setText(f"Đã nhận trang: {page.image_path}")

    def on_scan_finished(self, document):
        self.btn_scan.setEnabled(True)
        self.lbl_progress.setText("Quét hoàn tất!")
        QMessageBox.information(self, "Scan", f"Đã quét xong {document.get_page_count()} trang. Sẵn sàng OCR.")
        self.scan_completed.emit(document)
        self.accept()

    def on_error(self, msg):
        self.btn_scan.setEnabled(True)
        QMessageBox.critical(self, "Lỗi Scan", msg)

    def on_cancel(self):
        if hasattr(self, 'worker') and self.worker.isRunning():
            self.worker.cancel()
        self.reject()
