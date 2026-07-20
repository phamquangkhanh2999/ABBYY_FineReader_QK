from enum import Enum
from PySide6.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, 
                               QRadioButton, QLabel, QPushButton, QButtonGroup,
                               QFrame)
from PySide6.QtCore import Qt

class ExportMode(Enum):
    WORD_NATIVE = 1
    CLEAN_TEXT = 2
    SMART_LAYOUT = 3

class ExportDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Export Document")
        self.setMinimumWidth(400)
        
        self.selected_mode = ExportMode.WORD_NATIVE
        self.setup_ui()
        
    def setup_ui(self):
        layout = QVBoxLayout(self)
        
        # Title
        title = QLabel("Xuất ra file Word")
        title.setStyleSheet("font-size: 12pt; font-weight: bold; margin-bottom: 5px;")
        layout.addWidget(title)
        
        self.btn_group = QButtonGroup(self)
        
        # Option 1: Word Native
        self.rb_native = QRadioButton("Word Tiêu chuẩn (Giữ nguyên Layout)")
        self.rb_native.setChecked(True)
        self.rb_native.setStyleSheet("font-weight: bold;")
        self.btn_group.addButton(self.rb_native, ExportMode.WORD_NATIVE.value)
        
        desc_native = QLabel("Bảo toàn tối đa bố cục gốc\nSử dụng Engine của Microsoft Word")
        desc_native.setStyleSheet("color: #666; margin-left: 20px; margin-bottom: 10px;")
        
        layout.addWidget(self.rb_native)
        layout.addWidget(desc_native)
        
        # Option 2: Clean Text
        self.rb_clean = QRadioButton("Word Nội dung (Làm sạch Text)")
        self.rb_clean.setStyleSheet("font-weight: bold;")
        self.btn_group.addButton(self.rb_clean, ExportMode.CLEAN_TEXT.value)
        
        desc_clean = QLabel("Loại bỏ lỗi chữ lồng nhau, bóng chữ\nTốt nhất để chỉnh sửa nội dung")
        desc_clean.setStyleSheet("color: #666; margin-left: 20px; margin-bottom: 10px;")
        
        layout.addWidget(self.rb_clean)
        layout.addWidget(desc_clean)
        
        # Option 3: Smart Layout (Coming Soon)
        self.rb_smart = QRadioButton("Word Thông minh (Sắp ra mắt)")
        self.rb_smart.setStyleSheet("font-weight: bold;")
        self.rb_smart.setEnabled(False)
        self.btn_group.addButton(self.rb_smart, ExportMode.SMART_LAYOUT.value)
        
        desc_smart = QLabel("Tái tạo bố cục nâng cao bằng AI\nTính năng đang được phát triển")
        desc_smart.setStyleSheet("color: #999; margin-left: 20px; margin-bottom: 10px;")
        
        layout.addWidget(self.rb_smart)
        layout.addWidget(desc_smart)
        
        # Separator
        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        line.setFrameShadow(QFrame.Sunken)
        layout.addWidget(line)
        
        # Buttons
        btn_layout = QHBoxLayout()
        btn_layout.addStretch()
        
        self.btn_cancel = QPushButton("Hủy")
        self.btn_cancel.clicked.connect(self.reject)
        btn_layout.addWidget(self.btn_cancel)
        
        self.btn_export = QPushButton("Xuất file")
        self.btn_export.clicked.connect(self.accept)
        self.btn_export.setStyleSheet("background-color: #2196F3; color: white; padding: 5px 15px;")
        btn_layout.addWidget(self.btn_export)
        
        layout.addLayout(btn_layout)
        
    def get_selected_mode(self) -> ExportMode:
        mode_val = self.btn_group.checkedId()
        return ExportMode(mode_val)
