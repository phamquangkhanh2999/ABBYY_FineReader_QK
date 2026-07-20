from PySide6.QtWidgets import QWidget, QVBoxLayout, QListWidget, QLabel, QHBoxLayout, QPushButton
from PySide6.QtCore import Signal
from models.annotation import Annotation
from utils.logger import logger

class AnnotationPanel(QWidget):
    annotation_selected = Signal(Annotation)
    annotation_double_clicked = Signal(Annotation)
    annotation_deleted = Signal(Annotation)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.annotations = []
        self.setup_ui()

    def setup_ui(self):
        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(0, 0, 0, 0)
        
        # Header
        header_layout = QHBoxLayout()
        header_layout.addWidget(QLabel("<b>Annotations</b>"))
        
        self.btn_delete = QPushButton("Xóa")
        self.btn_delete.setEnabled(False)
        self.btn_delete.clicked.connect(self.on_delete_clicked)
        header_layout.addWidget(self.btn_delete)
        
        self.layout.addLayout(header_layout)

        # List
        self.list_widget = QListWidget()
        self.list_widget.itemClicked.connect(self.on_item_clicked)
        self.list_widget.itemDoubleClicked.connect(self.on_item_double_clicked)
        self.layout.addWidget(self.list_widget)

    def add_annotation(self, ann: Annotation):
        self.annotations.append(ann)
        self.refresh_list()
        
    def remove_annotation(self, ann: Annotation):
        if ann in self.annotations:
            self.annotations.remove(ann)
            self.refresh_list()

    def refresh_list(self):
        self.list_widget.clear()
        for idx, ann in enumerate(self.annotations):
            icon_str = "🟨" if ann.type.name == "HIGHLIGHT" else "💬" if ann.type.name == "COMMENT" else "📌"
            text = f"{icon_str} Page {ann.page_number + 1} - {ann.type.name}"
            self.list_widget.addItem(text)
            
    def on_item_clicked(self, item):
        idx = self.list_widget.row(item)
        if 0 <= idx < len(self.annotations):
            self.btn_delete.setEnabled(True)
            self.annotation_selected.emit(self.annotations[idx])
            
    def on_item_double_clicked(self, item):
        idx = self.list_widget.row(item)
        if 0 <= idx < len(self.annotations):
            self.annotation_double_clicked.emit(self.annotations[idx])
            
    def on_delete_clicked(self):
        row = self.list_widget.currentRow()
        if 0 <= row < len(self.annotations):
            ann = self.annotations[row]
            self.annotation_deleted.emit(ann)
            self.btn_delete.setEnabled(False)
