from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QFormLayout, QGroupBox, QPushButton
from PySide6.QtCore import Qt
from core.document_engine.document_model import DocumentModel

class DocumentInfoPanel(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()
        
    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignTop)
        
        # Tiêu đề
        title = QLabel("Thuộc tính Tài liệu")
        title.setStyleSheet("font-size: 16px; font-weight: bold; margin-bottom: 10px;")
        layout.addWidget(title)
        
        # Khung thống kê
        group_box = QGroupBox("Thống kê")
        form_layout = QFormLayout()
        
        self.lbl_pages = QLabel("0")
        self.lbl_paragraphs = QLabel("0")
        self.lbl_runs = QLabel("0")
        
        form_layout.addRow("Số trang:", self.lbl_pages)
        form_layout.addRow("Số đoạn văn:", self.lbl_paragraphs)
        form_layout.addRow("Khối text (Runs):", self.lbl_runs)
        
        group_box.setLayout(form_layout)
        layout.addWidget(group_box)
        
        layout.addStretch()
        
    def update_info(self, document: DocumentModel):
        if not document:
            self.lbl_pages.setText("0")
            self.lbl_paragraphs.setText("0")
            self.lbl_runs.setText("0")
            return
            
        self.lbl_pages.setText(str(len(document.pages)))
        
        total_paras = 0
        total_runs = 0
        for page in document.pages:
            total_paras += len(page.paragraphs)
            for p in page.paragraphs:
                total_runs += len(p.runs)
                
        self.lbl_paragraphs.setText(str(total_paras))
        self.lbl_runs.setText(str(total_runs))
