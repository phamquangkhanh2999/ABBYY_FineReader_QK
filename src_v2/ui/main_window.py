import sys
from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QPushButton, QLabel, QFrame, 
                             QSplitter, QStackedWidget, QToolBar)
from PySide6.QtCore import Qt, QSize
from PySide6.QtGui import QIcon, QFont

# Modern Dark Theme QSS (Based on DESIGN.md)
QSS_THEME = """
/* Base Background & Typography */
QWidget {
    background-color: #1E1E24;
    color: #F9FAFB;
    font-family: 'Segoe UI', 'Inter', Roboto, sans-serif;
    font-size: 14px;
}

/* Main Window & Splitters */
QMainWindow::separator {
    background: #3F3F46;
    width: 1px;
    height: 1px;
}

/* ToolBar */
QToolBar {
    background-color: #1E1E24;
    border-bottom: 1px solid #3F3F46;
    padding: 8px;
    spacing: 8px;
}

QToolBar QPushButton {
    background-color: transparent;
    border: none;
    border-radius: 8px;
    padding: 8px 16px;
    font-weight: bold;
    color: #9CA3AF;
}

QToolBar QPushButton:hover {
    background-color: #2B2B36;
    color: #F9FAFB;
}

QToolBar QPushButton:checked {
    background-color: #7C3AED;
    color: #FFFFFF;
}

/* Primary Action Buttons */
QPushButton#btnPrimary {
    background-color: #7C3AED;
    color: #FFFFFF;
    border: none;
    border-radius: 8px;
    padding: 10px 20px;
    font-weight: 600;
}

QPushButton#btnPrimary:hover {
    background-color: #8B5CF6;
}

QPushButton#btnPrimary:pressed {
    background-color: #6D28D9;
}

/* Panels / Cards */
QFrame#surfacePanel {
    background-color: #2B2B36;
    border-radius: 12px;
    border: 1px solid #3F3F46;
}

/* Labels */
QLabel#titleLabel {
    font-size: 24px;
    font-weight: bold;
    color: #F9FAFB;
}
QLabel#subLabel {
    font-size: 14px;
    color: #9CA3AF;
}
"""

class MainWindowV2(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("ABBYY FineReader QK - Professional Document Conversion")
        self.setMinimumSize(1200, 800)
        self.setStyleSheet(QSS_THEME)
        
        self.init_ui()
        
    def init_ui(self):
        # 1. Top Toolbar (Minimalist)
        toolbar = QToolBar("Main Toolbar")
        toolbar.setMovable(False)
        self.addToolBar(Qt.ToolBarArea.TopToolBarArea, toolbar)
        
        self.btn_import = QPushButton("Import")
        self.btn_recognize = QPushButton("Recognize")
        self.btn_export = QPushButton("Export")
        
        # Spacer
        spacer = QWidget()
        spacer.setSizePolicy(spacer.sizePolicy().Policy.Expanding, spacer.sizePolicy().Policy.Expanding)
        
        self.btn_start = QPushButton("Start Conversion")
        self.btn_start.setObjectName("btnPrimary")
        
        toolbar.addWidget(self.btn_import)
        toolbar.addWidget(self.btn_recognize)
        toolbar.addWidget(self.btn_export)
        toolbar.addWidget(spacer)
        toolbar.addWidget(self.btn_start)
        
        # 2. Central Layout (Splitter for side-by-side view)
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QHBoxLayout(central_widget)
        main_layout.setContentsMargins(16, 16, 16, 16)
        main_layout.setSpacing(16)
        
        splitter = QSplitter(Qt.Orientation.Horizontal)
        
        # Left Panel (Source Document / Thumbnails)
        left_panel = QFrame()
        left_panel.setObjectName("surfacePanel")
        left_layout = QVBoxLayout(left_panel)
        left_title = QLabel("Source Document")
        left_title.setObjectName("titleLabel")
        left_desc = QLabel("Drag & drop your PDF or Image here")
        left_desc.setObjectName("subLabel")
        left_layout.addWidget(left_title)
        left_layout.addWidget(left_desc)
        left_layout.addStretch()
        
        # Right Panel (Word Workspace / Results)
        right_panel = QFrame()
        right_panel.setObjectName("surfacePanel")
        right_layout = QVBoxLayout(right_panel)
        right_title = QLabel("Word Workspace")
        right_title.setObjectName("titleLabel")
        right_desc = QLabel("Editable Word document will appear here")
        right_desc.setObjectName("subLabel")
        right_layout.addWidget(right_title)
        right_layout.addWidget(right_desc)
        right_layout.addStretch()
        
        splitter.addWidget(left_panel)
        splitter.addWidget(right_panel)
        splitter.setSizes([400, 800])
        
        main_layout.addWidget(splitter)

def main():
    app = QApplication(sys.argv)
    window = MainWindowV2()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
