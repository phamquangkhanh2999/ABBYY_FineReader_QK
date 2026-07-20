from PySide6.QtWidgets import QGraphicsView, QGraphicsRectItem
from PySide6.QtGui import QMouseEvent, QPen, QColor, QBrush
from PySide6.QtCore import Qt, QRectF
from tools.base_tool import BaseTool
from utils.logger import logger
from utils.coordinate_converter import CoordinateConverter
from core.selection_manager import SelectionManager

class ObjectSelectTool(BaseTool):
    def __init__(self, viewer, pdf_viewer, selection_manager: SelectionManager):
        super().__init__(viewer)
        self.pdf_viewer = pdf_viewer
        self.selection_manager = selection_manager
        self.selection_boxes = []
        self.marquee = None
        self.start_pos = None

    def activate(self):
        self.viewer.setDragMode(QGraphicsView.NoDrag)
        
    def deactivate(self):
        self._clear_selection_boxes()
        if self.marquee and self.marquee.scene():
            self.marquee.scene().removeItem(self.marquee)
            self.marquee = None

    def mouse_press(self, event: QMouseEvent):
        scene_pos = self.viewer.mapToScene(event.pos())
        self.start_pos = scene_pos
        
        page_num = self.pdf_viewer.current_page
        if page_num is None or not self.pdf_viewer.engine.doc:
            return

        pdf_x, pdf_y = CoordinateConverter.scene_to_pdf(
            scene_pos.x(), scene_pos.y(), 
            self.pdf_viewer.engine.doc, page_num, self.pdf_viewer.zoom_factor
        )

        clicked_obj = self.pdf_viewer.engine.object_manager.get_object_at(page_num, pdf_x, pdf_y)
        
        if clicked_obj:
            if event.modifiers() & (Qt.ControlModifier | Qt.ShiftModifier):
                self.selection_manager.toggle(clicked_obj)
            else:
                self.selection_manager.select(clicked_obj)
            self._draw_selection_boxes()
            self.start_pos = None 
        else:
            if not (event.modifiers() & (Qt.ControlModifier | Qt.ShiftModifier)):
                self.selection_manager.clear()
                self._draw_selection_boxes()
            
            if not self.marquee:
                self.marquee = QGraphicsRectItem()
                pen = QPen(QColor(0, 120, 215))
                pen.setStyle(Qt.DashLine)
                self.marquee.setPen(pen)
                self.marquee.setBrush(QBrush(QColor(0, 120, 215, 50)))
                self.viewer.scene().addItem(self.marquee)
            self.marquee.setRect(QRectF(self.start_pos, self.start_pos))

    def mouse_move(self, event: QMouseEvent):
        if self.start_pos and self.marquee:
            scene_pos = self.viewer.mapToScene(event.pos())
            rect = QRectF(self.start_pos, scene_pos).normalized()
            self.marquee.setRect(rect)
            
    def mouse_release(self, event: QMouseEvent):
        if self.marquee:
            rect = self.marquee.rect()
            # Ở đây có thể xử lý việc chọn đối tượng nằm trong vùng rect
            if self.marquee.scene():
                self.marquee.scene().removeItem(self.marquee)
            self.marquee = None
        self.start_pos = None
