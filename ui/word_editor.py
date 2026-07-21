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
                background-color: #D97706;
                color: white;
                padding: 10px;
                font-size: 14px;
                font-weight: bold;
                border: none;
                border-radius: 8px;
            }
            QPushButton:hover {
                background-color: #B45309;
            }
        """)
        self.btn_edit_word.clicked.connect(self.request_edit_word.emit)
        layout.addWidget(self.btn_edit_word)
        
        # Text Preview
        self.text_editor = QTextEdit()
        self.text_editor.setReadOnly(True) # Chuyển thành Preview
        self.text_editor.setStyleSheet("""
            QTextEdit {
                background-color: #FFFFFF;
                color: #111827;
                padding: 40px;
                border: 1px solid #E5E7EB;
                border-radius: 12px;
                margin: 16px;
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
