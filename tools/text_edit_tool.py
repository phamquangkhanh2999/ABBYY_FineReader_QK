from tools.base_tool import BaseTool
from PySide6.QtGui import QMouseEvent, QCursor
from PySide6.QtWidgets import QGraphicsView
from PySide6.QtCore import Qt, QRectF
from core.pdf_object_manager import PDFObjectManager
from core.editor_session import EditorSession
from utils.coordinate_converter import CoordinateConverter

class TextEditTool(BaseTool):
    def __init__(self, view, viewer):
        super().__init__(view)
        self.view = view
        self.pdf_viewer = viewer
        self.session = EditorSession()
        self.tool_type = "EDIT_TEXT"
        
    def activate(self):
        self.view.setDragMode(QGraphicsView.NoDrag)
        self.view.viewport().setCursor(QCursor(Qt.IBeamCursor))
        
    def deactivate(self):
        self.view.viewport().setCursor(QCursor(Qt.ArrowCursor))
        
    def mouse_press(self, event: QMouseEvent):
        if event.button() != Qt.LeftButton:
            return
            
        scene_pos = self.view.mapToScene(event.pos())
        
        doc = self.pdf_viewer.engine.doc
        if not doc: return
        
        page_num = self.pdf_viewer.current_page
        page = doc.load_page(page_num)
        objects = PDFObjectManager.get_objects_at_page(page, page_num)
        
        scale = self.pdf_viewer.zoom_factor
        page_width, page_height = page.rect.width, page.rect.height
        
        clicked_obj = None
        for obj in objects:
            if obj.type == "text":
                x0, y0, x1, y1 = obj.bbox
                qt_rect = CoordinateConverter.pdf_to_qt(
                    (x0, y0, x1, y1), scale
                )
                rect_f = QRectF(*qt_rect)
                if rect_f.contains(scene_pos):
                    clicked_obj = obj
                    break
                    
        if clicked_obj:
            self.session.start_edit(clicked_obj)
            
            x0, y0, x1, y1 = clicked_obj.bbox
            qt_rect = CoordinateConverter.pdf_to_qt(
                (x0, y0, x1, y1), scale
            )
            
            view_pos = self.view.mapFromScene(qt_rect[0], qt_rect[1])
            self.pdf_viewer.text_editor.setGeometry(
                view_pos.x() - 5, view_pos.y() - 5, qt_rect[2] + 20, qt_rect[3] + 20
            )
            self.pdf_viewer.text_editor.setText(clicked_obj.text)
            
            font = self.pdf_viewer.text_editor.font()
            font.setPointSizeF(clicked_obj.font_size * scale * 0.75) 
            self.pdf_viewer.text_editor.setFont(font)
            
            self.pdf_viewer.text_editor.show()
            self.pdf_viewer.text_editor.setFocus()

    def mouse_move(self, event):
        pass
        
    def mouse_release(self, event):
        pass
