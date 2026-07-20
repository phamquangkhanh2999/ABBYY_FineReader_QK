from PySide6.QtWidgets import QWidget, QVBoxLayout, QTextEdit, QLabel, QProgressBar
from PySide6.QtCore import Qt
from models.document import DocumentPage

class OCRPanel(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()

    def setup_ui(self):
        self.layout = QVBoxLayout(self)
        
        self.status_label = QLabel("Chưa có kết quả OCR", self)
        self.layout.addWidget(self.status_label)

        self.progress_bar = QProgressBar(self)
        self.progress_bar.setVisible(False)
        self.progress_bar.setRange(0, 0) # Indeterminate mode
        self.layout.addWidget(self.progress_bar)

        self.text_result = QTextEdit(self)
        self.text_result.setReadOnly(True)
        self.text_result.setPlaceholderText("Kết quả OCR sẽ hiển thị tại đây...")
        self.layout.addWidget(self.text_result)

    def set_loading(self, is_loading: bool, message: str = ""):
        self.progress_bar.setVisible(is_loading)
        if message:
            self.status_label.setText(message)
        if is_loading:
            self.text_result.clear()

    def display_result(self, page: DocumentPage):
        self.set_loading(False, "Hoàn thành!")
        text_lines = []
        for block in page.blocks:
            text_lines.append(f"{block.text} (Conf: {block.confidence:.2f})")
        
        if not text_lines:
            self.text_result.setText("Không tìm thấy văn bản.")
        else:
            self.text_result.setText("\n".join(text_lines))
