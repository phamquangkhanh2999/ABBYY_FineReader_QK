from PySide6.QtWidgets import QGraphicsView
from PySide6.QtGui import QMouseEvent
from PySide6.QtCore import Qt
from tools.base_tool import BaseTool

class HandTool(BaseTool):
    def activate(self):
        self.viewer.setDragMode(QGraphicsView.ScrollHandDrag)
        
    def deactivate(self):
        pass

    def mouse_press(self, event: QMouseEvent):
        QGraphicsView.mousePressEvent(self.viewer, event)

    def mouse_move(self, event: QMouseEvent):
        QGraphicsView.mouseMoveEvent(self.viewer, event)

    def mouse_release(self, event: QMouseEvent):
        QGraphicsView.mouseReleaseEvent(self.viewer, event)
