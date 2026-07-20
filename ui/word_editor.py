from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QTextEdit, QToolBar, QFontComboBox, QSpinBox, 
    QComboBox
)
from PySide6.QtGui import QFont, QIcon, QTextCharFormat, QTextCursor, QActionGroup, QAction
from PySide6.QtCore import Qt

class WordEditorWorkspace(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        
        # Format Toolbar
        self.format_toolbar = QToolBar("Định Dạng")
        self.format_toolbar.setMovable(False)
        layout.addWidget(self.format_toolbar)
        
        # Text Editor
        self.text_editor = QTextEdit()
        self.text_editor.setStyleSheet("""
            QTextEdit {
                background-color: #ffffff;
                color: #000000;
                padding: 40px;
                border: 1px solid #cccccc;
            }
        """)
        font = QFont("Arial", 12)
        self.text_editor.setFont(font)
        layout.addWidget(self.text_editor)
        
        self.setup_format_actions()
        self.text_editor.currentCharFormatChanged.connect(self.font_changed)
        self.text_editor.cursorPositionChanged.connect(self.alignment_changed)

    def setup_format_actions(self):
        # Font Family
        self.font_combo = QFontComboBox()
        self.font_combo.currentFontChanged.connect(self.text_editor.setCurrentFont)
        self.format_toolbar.addWidget(self.font_combo)
        
        # Font Size
        self.size_spin = QSpinBox()
        self.size_spin.setRange(8, 72)
        self.size_spin.setValue(12)
        self.size_spin.valueChanged.connect(self.text_editor.setFontPointSize)
        self.format_toolbar.addWidget(self.size_spin)
        
        self.format_toolbar.addSeparator()
        
        # Bold
        self.action_bold = QAction("B", self)
        self.action_bold.setCheckable(True)
        font = self.action_bold.font(); font.setBold(True); self.action_bold.setFont(font)
        self.action_bold.triggered.connect(lambda c: self.text_editor.setFontWeight(QFont.Bold if c else QFont.Normal))
        self.format_toolbar.addAction(self.action_bold)
        
        # Italic
        self.action_italic = QAction("I", self)
        self.action_italic.setCheckable(True)
        font = self.action_italic.font(); font.setItalic(True); self.action_italic.setFont(font)
        self.action_italic.triggered.connect(self.text_editor.setFontItalic)
        self.format_toolbar.addAction(self.action_italic)
        
        self.format_toolbar.addSeparator()
        
        # Alignment
        self.align_group = QActionGroup(self)
        self.action_align_left = QAction("Left", self); self.action_align_left.setCheckable(True)
        self.action_align_center = QAction("Center", self); self.action_align_center.setCheckable(True)
        self.action_align_right = QAction("Right", self); self.action_align_right.setCheckable(True)
        
        self.align_group.addAction(self.action_align_left)
        self.align_group.addAction(self.action_align_center)
        self.align_group.addAction(self.action_align_right)
        
        self.action_align_left.triggered.connect(lambda: self.text_editor.setAlignment(Qt.AlignLeft))
        self.action_align_center.triggered.connect(lambda: self.text_editor.setAlignment(Qt.AlignCenter))
        self.action_align_right.triggered.connect(lambda: self.text_editor.setAlignment(Qt.AlignRight))
        
        self.format_toolbar.addAction(self.action_align_left)
        self.format_toolbar.addAction(self.action_align_center)
        self.format_toolbar.addAction(self.action_align_right)
        self.action_align_left.setChecked(True)

    def font_changed(self, format: QTextCharFormat):
        self.font_combo.setCurrentFont(format.font())
        if format.fontPointSize() > 0:
            self.size_spin.setValue(int(format.fontPointSize()))
        self.action_bold.setChecked(format.font().bold())
        self.action_italic.setChecked(format.font().italic())
        
    def alignment_changed(self):
        align = self.text_editor.alignment()
        if align & Qt.AlignLeft:
            self.action_align_left.setChecked(True)
        elif align & Qt.AlignCenter:
            self.action_align_center.setChecked(True)
        elif align & Qt.AlignRight:
            self.action_align_right.setChecked(True)

    def set_html(self, html_content: str):
        self.text_editor.setHtml(html_content)
        
    def set_plain_text(self, text: str):
        self.text_editor.setPlainText(text)
        
    def get_document(self):
        return self.text_editor.document()
