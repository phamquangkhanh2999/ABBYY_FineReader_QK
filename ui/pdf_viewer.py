from PySide6.QtWidgets import QWidget, QVBoxLayout, QGraphicsView, QGraphicsScene, QTextEdit
from PySide6.QtCore import Qt, Signal, QPointF, QEvent
from PySide6.QtGui import QWheelEvent, QMouseEvent, QPen, QColor, QPainter
from utils.logger import logger
from core.pdf_engine import PDFEngine
from core.pdf_renderer import PDFRenderer
from utils.coordinate_converter import CoordinateConverter
from core.tool_manager import ToolManager
from tools.hand_tool import HandTool
from tools.annotation_tool import AnnotationTool
from tools.object_select_tool import ObjectSelectTool
from core.selection_manager import SelectionManager


class PDFViewer(QWidget):
    page_changed = Signal(int)
    annotation_drawn = Signal(int, tuple) # page_num, qt_rect (x, y, w, h)
    text_edited = Signal(object, str) # old_obj, new_text
    objects_deleted = Signal(list) # list of selected objects

    def __init__(self, parent=None):
        super().__init__(parent)
        self.engine = PDFEngine()
        self.current_page = 0
        self.zoom_factor = 1.0
        self.view_mode = "scroll" # "scroll" or "single"
        
        self.selection_manager = SelectionManager()
        self.tool_manager = ToolManager()
        self.setup_ui()
        self.setup_tools()
        logger.info("PDFViewer initialized with ToolManager.")

    def setup_tools(self):
        hand = HandTool(self.view)
        highlight = AnnotationTool(self.view, self)
        highlight.tool_type = "HIGHLIGHT"
        comment = AnnotationTool(self.view, self)
        comment.tool_type = "COMMENT"
        
        select_obj = ObjectSelectTool(self.view, self, self.selection_manager)
        
        from tools.text_edit_tool import TextEditTool
        edit_text = TextEditTool(self.view, self)
        
        self.tool_manager.register_tool("HAND", hand)
        self.tool_manager.register_tool("HIGHLIGHT", highlight)
        self.tool_manager.register_tool("COMMENT", comment)
        self.tool_manager.register_tool("SELECT_OBJECT", select_obj)
        self.tool_manager.register_tool("EDIT_TEXT", edit_text)
        
        self.tool_manager.set_tool("HAND")

    def setup_ui(self):
        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(0, 0, 0, 0)
        
        self.view = QGraphicsView()
        self.scene = QGraphicsScene()
        self.view.setScene(self.scene)
        
        self.view.setRenderHints(self.view.renderHints() | QPainter.SmoothPixmapTransform)
        self.view.setDragMode(QGraphicsView.ScrollHandDrag)
        self.view.setStyleSheet("background-color: #333333;")
        
        # Bắt sự kiện chuột trên view/scene
        self.view.viewport().installEventFilter(self)
        self.view.mousePressEvent = self.on_mouse_press
        self.view.mouseMoveEvent = self.on_mouse_move
        self.view.mouseReleaseEvent = self.on_mouse_release
        self.view.keyPressEvent = self.on_key_press
        
        # Inline Text Editor Overlay
        self.text_editor = QTextEdit(self.view)
        self.text_editor.hide()
        self.text_editor.setStyleSheet("background: white; border: 1px dashed blue; color: black; padding: 2px;")
        self.text_editor.installEventFilter(self)
        
        self.layout.addWidget(self.view)
        
    def eventFilter(self, obj, event):
        if obj == self.text_editor and event.type() == QEvent.FocusOut:
            self.commit_text_edit()
        return super().eventFilter(obj, event)
        
    def commit_text_edit(self):
        from core.editor_session import EditorSession
        session = EditorSession()
        
        if not session.is_editing:
            return
            
        new_text = self.text_editor.toPlainText().strip()
        self.text_editor.hide()
        
        if new_text != session.original_text:
            self.text_edited.emit(session.current_object, new_text)
            
        session.end_edit()

    def on_key_press(self, event):
        if event.key() in (Qt.Key_Delete, Qt.Key_Backspace):
            selected = self.selection_manager.get_selected()
            if selected:
                self.objects_deleted.emit(selected)
        QGraphicsView.keyPressEvent(self.view, event)

    def set_tool_mode(self, mode: str):
        self.tool_manager.set_tool(mode)
            
    def display_pdf(self):
        if not self.engine.doc:
            return
            
        self.scene.clear()
        
        if self.view_mode == "single":
            self._render_single_page()
        else:
            self._render_continuous()

    def _render_single_page(self):
        pixmap = PDFRenderer.render_page(self.engine.doc, self.current_page, self.zoom_factor)
        if not pixmap.isNull():
            self.scene.addPixmap(pixmap)
            self.scene.setSceneRect(0, 0, pixmap.width(), pixmap.height())

    def _render_continuous(self):
        # Demo Continuous: Render 5 trang hiện tại (hoặc tất cả nếu ít trang)
        y_offset = 0
        page_count = self.engine.get_page_count()
        
        # Chỉ render tối đa 10 trang để tránh lag nếu file lớn, thực tế sẽ cần logic lazy load phức tạp hơn trên Scene
        for i in range(min(10, page_count)):
            pixmap = PDFRenderer.render_page(self.engine.doc, i, self.zoom_factor)
            if not pixmap.isNull():
                item = self.scene.addPixmap(pixmap)
                item.setPos(0, y_offset)
                y_offset += pixmap.height() + 20 # margin
                
        self.scene.setSceneRect(self.scene.itemsBoundingRect())

    def zoom_in(self):
        self.zoom_factor *= 1.2
        self.view.scale(1.2, 1.2)

    def zoom_out(self):
        self.zoom_factor /= 1.2
        self.view.scale(1 / 1.2, 1 / 1.2)

    def next_page(self):
        if self.view_mode == "single" and self.current_page < self.engine.get_page_count() - 1:
            self.current_page += 1
            self.display_pdf()
            self.page_changed.emit(self.current_page)

    def prev_page(self):
        if self.view_mode == "single" and self.current_page > 0:
            self.current_page -= 1
            self.display_pdf()
            self.page_changed.emit(self.current_page)

    # ---------------- Interaction Layer ----------------
    def on_mouse_press(self, event: QMouseEvent):
        self.tool_manager.handle_mouse_press(event)

    def on_mouse_move(self, event: QMouseEvent):
        self.tool_manager.handle_mouse_move(event)

    def on_mouse_release(self, event: QMouseEvent):
        self.tool_manager.handle_mouse_release(event)
