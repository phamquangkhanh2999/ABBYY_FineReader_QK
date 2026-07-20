from PySide6.QtWidgets import QGraphicsView
from PySide6.QtGui import QMouseEvent, QPen
from PySide6.QtCore import Qt
from tools.base_tool import BaseTool
from utils.logger import logger

class AnnotationTool(BaseTool):
    def __init__(self, viewer, pdf_viewer):
        super().__init__(viewer)
        self.pdf_viewer = pdf_viewer
        self.drag_start = None
        self.current_rect_item = None
        self.tool_type = "HIGHLIGHT" # Or COMMENT, etc.

    def activate(self):
        self.viewer.setDragMode(QGraphicsView.NoDrag)
        
    def deactivate(self):
        if self.current_rect_item:
            self.viewer.scene().removeItem(self.current_rect_item)
            self.current_rect_item = None

    def mouse_press(self, event: QMouseEvent):
        if event.button() == Qt.LeftButton:
            self.drag_start = self.viewer.mapToScene(event.pos())
            self.current_rect_item = self.viewer.scene().addRect(
                self.drag_start.x(), self.drag_start.y(), 0, 0, QPen(Qt.red, 2)
            )

    def mouse_move(self, event: QMouseEvent):
        if self.drag_start and self.current_rect_item:
            current_pos = self.viewer.mapToScene(event.pos())
            x = min(self.drag_start.x(), current_pos.x())
            y = min(self.drag_start.y(), current_pos.y())
            w = abs(current_pos.x() - self.drag_start.x())
            h = abs(current_pos.y() - self.drag_start.y())
            self.current_rect_item.setRect(x, y, w, h)

    def mouse_release(self, event: QMouseEvent):
        if event.button() == Qt.LeftButton and self.current_rect_item:
            rect = self.current_rect_item.rect()
            self.viewer.scene().removeItem(self.current_rect_item)
            self.current_rect_item = None
            self.drag_start = None
            
            if rect.width() > 5 and rect.height() > 5:
                qt_rect = (rect.x(), rect.y(), rect.width(), rect.height())
                # Gọi signal của pdf_viewer
                self.pdf_viewer.annotation_drawn.emit(self.tool_type, self.pdf_viewer.current_page, qt_rect)
