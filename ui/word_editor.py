from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QTextEdit, QPushButton
)
from PySide6.QtGui import QFont
from PySide6.QtCore import Qt, Signal

class WordEditorWorkspace(QWidget):
    request_edit_word = Signal() # Tín hiệu yêu cầu mở bằng MS Word
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        
        # Nút Mở bằng MS Word
        self.btn_edit_word = QPushButton("Edit in Microsoft Word")
        self.btn_edit_word.setStyleSheet("""
            QPushButton {
                background-color: #2b579a;
                color: white;
                padding: 10px;
                font-size: 14px;
                font-weight: bold;
                border: none;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #366ac2;
            }
        """)
        self.btn_edit_word.clicked.connect(self.request_edit_word.emit)
        layout.addWidget(self.btn_edit_word)
        
        # Text Preview
        self.text_editor = QTextEdit()
        self.text_editor.setReadOnly(True) # Chuyển thành Preview
        self.text_editor.setStyleSheet("""
            QTextEdit {
                background-color: #f5f5f5;
                color: #333333;
                padding: 20px;
                border: none;
            }
        """)
        font = QFont("Arial", 11)
        self.text_editor.setFont(font)
        layout.addWidget(self.text_editor)

    def setup_format_actions(self):
        # Font Family
        self.font_combo = QFontComboBox()
        self.font_combo.currentFontChanged.connect(self.text_editor.setCurrentFont)
        self.format_toolbar.addWidget(self.font_combo)
        


    def set_html(self, html_content: str):
        self.text_editor.setHtml(html_content)
        
    def set_plain_text(self, text: str):
        self.text_editor.setPlainText(text)
        
    def get_document(self):
        return self.text_editor.document()
