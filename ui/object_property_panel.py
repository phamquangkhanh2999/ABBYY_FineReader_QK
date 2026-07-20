from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                               QTextEdit, QLineEdit, QGroupBox)
from PySide6.QtCore import Signal
from models.pdf_object import TextObject

class ObjectPropertyPanel(QWidget):
    apply_text_edit = Signal(object, str)
    apply_transform = Signal(object, tuple)
    apply_replace_image = Signal(object, str)
    apply_delete_multiple = Signal(list)
    apply_alignment = Signal(str)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.current_obj = None
        self.setup_ui()

    def setup_ui(self):
        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(10, 10, 10, 10)
        
        self.lbl_title = QLabel("<b>Properties</b>")
        self.layout.addWidget(self.lbl_title)
        
        # Text Properties
        self.text_group = QGroupBox("Text")
        text_layout = QVBoxLayout(self.text_group)
        
        self.text_content = QTextEdit()
        self.text_content.setReadOnly(True)
        self.text_content.setMaximumHeight(80)
        text_layout.addWidget(QLabel("Content:"))
        text_layout.addWidget(self.text_content)
        
        font_layout = QHBoxLayout()
        self.lbl_font = QLabel("-")
        font_layout.addWidget(QLabel("Font:"))
        font_layout.addWidget(self.lbl_font)
        text_layout.addLayout(font_layout)
        
        size_layout = QHBoxLayout()
        self.lbl_size = QLabel("-")
        size_layout.addWidget(QLabel("Size:"))
        size_layout.addWidget(self.lbl_size)
        text_layout.addLayout(size_layout)
        
        color_layout = QHBoxLayout()
        self.lbl_color = QLabel("-")
        color_layout.addWidget(QLabel("Color:"))
        color_layout.addWidget(self.lbl_color)
        text_layout.addLayout(color_layout)
        
        self.layout.addWidget(self.text_group)
        
        # Position Properties
        self.pos_group = QGroupBox("Position")
        pos_layout = QVBoxLayout(self.pos_group)
        
        self.lbl_x = QLabel("-")
        self.lbl_y = QLabel("-")
        self.lbl_w = QLabel("-")
        self.lbl_h = QLabel("-")
        
        row1 = QHBoxLayout()
        row1.addWidget(QLabel("X:")); row1.addWidget(self.lbl_x)
        row1.addWidget(QLabel("Y:")); row1.addWidget(self.lbl_y)
        pos_layout.addLayout(row1)
        
        row2 = QHBoxLayout()
        row2.addWidget(QLabel("Width:")); row2.addWidget(self.lbl_w)
        row2.addWidget(QLabel("Height:")); row2.addWidget(self.lbl_h)
        pos_layout.addLayout(row2)
        
        self.layout.addWidget(self.pos_group)
        self.layout.addStretch()

    def set_selected_objects(self, objs):
        self.current_obj = objs[0] if objs else None
        
        if not self.current_obj:
            self.text_content.clear()
            self.lbl_font.setText("-")
            self.lbl_size.setText("-")
            self.lbl_color.setText("-")
            self.lbl_x.setText("-")
            self.lbl_y.setText("-")
            self.lbl_w.setText("-")
            self.lbl_h.setText("-")
            return
            
        x0, y0, x1, y1 = self.current_obj.bbox
        self.lbl_x.setText(f"{x0:.1f}")
        self.lbl_y.setText(f"{y0:.1f}")
        self.lbl_w.setText(f"{x1-x0:.1f}")
        self.lbl_h.setText(f"{y1-y0:.1f}")
        
        if isinstance(self.current_obj, TextObject) or self.current_obj.type == "text":
            self.text_group.show()
            self.text_content.setText(getattr(self.current_obj, "text", ""))
            self.lbl_font.setText(getattr(self.current_obj, "font", "Unknown"))
            self.lbl_size.setText(f"{getattr(self.current_obj, 'font_size', 12):.1f}")
            color = getattr(self.current_obj, "color", (0,0,0))
            self.lbl_color.setText(f"RGB{color}")
        else:
            self.text_group.hide()
