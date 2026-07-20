import sys
import qdarktheme
from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QFileDialog, QMessageBox, QTabWidget,
    QToolBar, QStatusBar, QLabel, QDockWidget, QMenu, QComboBox, QStackedWidget,
    QPushButton, QTextEdit, QApplication, QProgressDialog
)
from PySide6.QtCore import Qt, QTimer, QThread, Signal
from PySide6.QtGui import QAction, QIcon
from ui.document_info_panel import DocumentInfoPanel

class WordConvertWorker(QThread):
    finished = Signal(bool, str)
    
    def __init__(self, pdf_path, docx_path):
        super().__init__()
        self.pdf_path = pdf_path
        self.docx_path = docx_path
        
    def run(self):
        import pythoncom
        pythoncom.CoInitialize() # Khởi tạo COM context cho Thread
        from core.office_engine.word_converter import WordConverter
        converter = WordConverter()
        success = converter.convert_pdf_to_docx(self.pdf_path, self.docx_path)
        pythoncom.CoUninitialize()
        self.finished.emit(success, self.docx_path)

from utils.logger import logger
from config.features import FEATURES
from ui.word_editor import WordEditorWorkspace
from core.document_engine.pdf_analyzer import PDFAnalyzer
from core.word_engine.html_renderer import HTMLRenderer
from ui.ocr_panel import OCRPanel
from ui.thumbnail_panel import ThumbnailPanel
from ui.scanner_dialog import ScannerDialog
from ui.compare_panel import ComparePanel
from ui.annotation_panel import AnnotationPanel
from ui.object_property_panel import ObjectPropertyPanel
from workers.ocr_worker import OCRWorker
from workers.pdf_worker import PDFOpenWorker
from services.session_manager import SessionManager
from core.command_manager import (CommandManager, AddAnnotationCommand, DeleteAnnotationCommand, 
                                  EditTextCommand, DeletePDFObjectCommand, ReplaceImageCommand, TransformObjectCommand, MacroCommand)
from core.pdf_annotation import PDFAnnotationManager
from core.change_tracker import ChangeTracker
from core.diagnostic_manager import DiagnosticManager
from tools.alignment_manager import AlignmentManager
from models.annotation import Annotation, AnnotationType
from ui.change_history_panel import ChangeHistoryPanel
from ui.about_dialog import AboutDialog
from utils.coordinate_converter import CoordinateConverter
from services.pdf_save_service import PDFSaveService
from config.settings import settings
import os

class MainWindow(QMainWindow):
    def __init__(self, recovery_manager=None):
        super().__init__()
        self.recovery_manager = recovery_manager
        self.setWindowTitle("OCR PDF Pro")
        self.resize(1200, 800)
        
        self.current_theme = settings.get("theme", "light")
        self.apply_theme()
        
        self.session_manager = SessionManager()
        self.session_manager.session_created.connect(self.on_session_created)
        
        self.cmd_manager = CommandManager()
        self.change_tracker = ChangeTracker(self.cmd_manager)
        self.annotation_manager = PDFAnnotationManager(self.cmd_manager)
        
        self.setup_ui()
        
        # Tạo session mặc định lúc khởi động
        self.session_manager.create_session("Khởi động mặc định")
        
        logger.info("MainWindow initialized.")

    def on_session_created(self, session):
        self.status.showMessage(f"Session {session.id} started.")

    def apply_theme(self):
        try:
            import qdarktheme
            from PySide6.QtWidgets import QApplication
            app = QApplication.instance()
            if app:
                app.setStyleSheet(qdarktheme.load_stylesheet(self.current_theme))
        except ImportError:
            pass
        logger.info(f"Theme applied: {self.current_theme}")

    def toggle_theme(self):
        self.current_theme = "light" if self.current_theme == "dark" else "dark"
        self.apply_theme()

    def setup_ui(self):
        self.create_actions()
        self.create_menus()
        self.create_toolbars()
        self.create_central_widget()
        self.create_docks()
        self.create_status_bar()
        
        # Ẩn Toolbar và Dock ở màn hình Startup
        self.editor_toolbar.hide()
        self.right_dock.hide()
        self.left_dock.hide()

    def create_actions(self):
        # File Actions
        self.action_open = QAction("Mở (Open)", self)
        self.action_open.setStatusTip("Mở một tài liệu")
        self.action_open.triggered.connect(self.on_open_pdf)
        
        self.action_exit = QAction("Thoát", self)
        self.action_exit.triggered.connect(self.close)

        # Theme Actions
        self.action_toggle_theme = QAction("Đổi Giao Diện Sáng/Tối", self)
        self.action_toggle_theme.triggered.connect(self.toggle_theme)

        # Tool Actions
        self.action_scan = QAction("Quét Ảnh (Scan)", self)
        self.action_scan.setStatusTip("Scan tài liệu từ máy quét")
        self.action_scan.triggered.connect(self.on_scan_dialog)
        self.action_ocr = QAction("Chạy OCR", self)
        self.action_ocr.setStatusTip("Nhận diện văn bản từ ảnh")
        self.action_ocr.triggered.connect(self.on_ocr)
        self.action_compare = QAction("So Sánh PDF", self)
        self.action_compare.setStatusTip("So sánh 2 tài liệu")
        self.action_compare.triggered.connect(self.on_compare)
        self.action_export_word = QAction("Lưu thành Word (.docx)", self)
        self.action_export_word.triggered.connect(self.on_save_docx)

    def create_menus(self):
        menubar = self.menuBar()
        
        file_menu = menubar.addMenu("Tập Tin")
        
        self.action_new_project = QAction("Dự Án Mới", self)
        file_menu.addAction(self.action_new_project)
        
        file_menu.addAction(self.action_open)
        file_menu.addAction(self.action_export_word)
        
        self.recent_menu = file_menu.addMenu("Tài Liệu Gần Đây")
        self.populate_recent_menu()
        
        file_menu.addSeparator()
        file_menu.addAction(self.action_exit)

        view_menu = menubar.addMenu("Hiển Thị")
        view_menu.addAction(self.action_toggle_theme)

        tools_menu = menubar.addMenu("Công Cụ")
        tools_menu.addAction(self.action_scan)
        tools_menu.addAction(self.action_ocr)
        
        # --- Help Menu ---
        self.help_menu = QMenu("Trợ Giúp", self)
        
        self.act_export_diag = QAction("Xuất File Chẩn Đoán (Diagnostics)", self)
        self.act_export_diag.triggered.connect(self.on_export_diagnostic)
        self.help_menu.addAction(self.act_export_diag)
        
        self.help_menu.addSeparator()
        
        self.act_about = QAction("Giới Thiệu", self)
        self.act_about.triggered.connect(self.on_about)
        self.help_menu.addAction(self.act_about)
        
        menubar.addMenu(self.help_menu)

    def populate_recent_menu(self):
        # Mock recent documents for now, will integrate with DB later
        self.recent_menu.addAction("Contract_v2.pdf")
        self.recent_menu.addAction("Invoice_001.pdf")

    def create_toolbars(self):
        self.toolbar = QToolBar("Thanh Công Cụ Chính")
        self.addToolBar(self.toolbar)
        
        self.toolbar.addAction(self.action_open)
        
        self.action_save_pdf = QAction("Lưu PDF", self)
        self.action_save_pdf.triggered.connect(self.on_save_pdf)
        self.toolbar.addAction(self.action_save_pdf)
        
        if FEATURES.get("ocr", False):
            self.action_save_word = QAction("Lưu Word", self)
            self.action_save_word.triggered.connect(self.on_save_word)
            self.toolbar.addAction(self.action_open)
        self.toolbar.addAction(self.action_export_word)
        self.toolbar.addSeparator()
        self.toolbar.addAction(self.action_scan)
        self.toolbar.addAction(self.action_ocr)
        
        if FEATURES.get("compare", False):
            self.toolbar.addAction(self.action_compare)
            
        if FEATURES.get("ocr", False):
            self.toolbar.addSeparator()
            self.engine_selector = QComboBox()
            self.engine_selector.addItems(["Auto", "PaddleOCR", "EasyOCR"])
            
            current_engine = settings.get("ocr_engine", "auto").capitalize()
            if current_engine.lower() == "paddle": current_engine = "PaddleOCR"
            if current_engine.lower() == "easyocr": current_engine = "EasyOCR"
            
            self.engine_selector.setCurrentText(current_engine)
            self.engine_selector.currentTextChanged.connect(
                lambda text: settings.set("ocr_engine", text.lower().replace("paddleocr", "paddle"))
            )
            self.toolbar.addWidget(QLabel(" Engine: "))
            self.toolbar.addWidget(self.engine_selector)

            self.lang_selector = QComboBox()
            self.lang_selector.addItems(["Vietnamese", "English"])
            self.toolbar.addWidget(QLabel(" Ngôn ngữ: "))
            self.toolbar.addWidget(self.lang_selector)
        
        # Editor Toolbar chỉ chứa các công cụ Undo/Redo giống Word
        self.editor_toolbar = QToolBar("Thanh Chỉnh Sửa")
        self.addToolBar(self.editor_toolbar)
        
        self.action_undo = QAction("↶ Hoàn Tác (Undo)", self)
        self.action_undo.triggered.connect(self.on_undo)
        self.action_redo = QAction("↷ Làm Lại (Redo)", self)
        self.action_redo.triggered.connect(self.on_redo)
        
        self.editor_toolbar.addAction(self.action_undo)
        self.editor_toolbar.addAction(self.action_redo)
        
        # self.toolbar.addSeparator()
        # self.toolbar.addAction(self.action_toggle_theme)

    def create_docks(self):
        # Left Dock
        self.left_dock = QDockWidget("Danh Sách Trang", self)
        self.left_dock.setAllowedAreas(Qt.LeftDockWidgetArea | Qt.RightDockWidgetArea)
        
        self.thumbnail_panel = ThumbnailPanel()
        self.left_dock.setWidget(self.thumbnail_panel)
        self.addDockWidget(Qt.LeftDockWidgetArea, self.left_dock)

        # Right Dock
        self.right_dock = QDockWidget("Thuộc Tính", self)
        self.right_dock.setAllowedAreas(Qt.LeftDockWidgetArea | Qt.RightDockWidgetArea)
        
        self.right_tabs = QTabWidget()
        
        # Properties Tab
        from ui.document_info_panel import DocumentInfoPanel
        self.properties_panel = DocumentInfoPanel()
        self.right_tabs.addTab(self.properties_panel, "Thông Tin File")
        
        if FEATURES.get("ocr", False):
            self.ocr_panel = OCRPanel()
            self.right_tabs.addTab(self.ocr_panel, "Kết Quả OCR")
            
        if FEATURES.get("compare", False):
            self.compare_panel = ComparePanel()
            self.right_tabs.addTab(self.compare_panel, "So Sánh")
            
        if FEATURES.get("annotation", False):
            self.ann_panel = AnnotationPanel()
            self.ann_panel.annotation_deleted.connect(self.on_annotation_deleted)
            self.ann_panel.annotation_double_clicked.connect(self.on_annotation_double_clicked)
            self.right_tabs.addTab(self.ann_panel, "Ghi Chú")
            
        # Object Properties Tab
        self.prop_panel = ObjectPropertyPanel()
        self.prop_panel.apply_text_edit.connect(self.on_apply_text_edit)
        self.prop_panel.apply_transform.connect(self.on_apply_transform)
        self.prop_panel.apply_replace_image.connect(self.on_apply_replace_image)
        self.prop_panel.apply_delete_multiple.connect(self.on_apply_delete_multiple)
        self.prop_panel.apply_alignment.connect(self.on_apply_alignment)
        self.right_tabs.addTab(self.prop_panel, "Thuộc Tính")
        
        # Ẩn History Panel trong Phase 8F
        # self.history_panel = ChangeHistoryPanel(self.change_tracker)
        # self.right_tabs.addTab(self.history_panel, "Lịch Sử")
        
        self.right_dock.setWidget(self.right_tabs)
        self.addDockWidget(Qt.RightDockWidgetArea, self.right_dock)

    def create_central_widget(self):
        self.stacked_widget = QStackedWidget()
        
        # Startup Screen (Index 0)
        self.startup_widget = QWidget()
        startup_layout = QVBoxLayout(self.startup_widget)
        startup_layout.setAlignment(Qt.AlignCenter)
        
        title_label = QLabel("OCR PDF Pro")
        font = title_label.font()
        font.setPointSize(24)
        font.setBold(True)
        title_label.setFont(font)
        title_label.setAlignment(Qt.AlignCenter)
        
        open_btn = QPushButton("Open PDF")
        open_btn.setFixedSize(200, 50)
        open_btn.clicked.connect(self.on_open_pdf)
        
        drag_label = QLabel("Drag PDF here")
        drag_label.setAlignment(Qt.AlignCenter)
        drag_label.setStyleSheet("color: gray; margin-top: 20px;")
        
        startup_layout.addWidget(title_label)
        startup_layout.addWidget(open_btn, 0, Qt.AlignHCenter)
        startup_layout.addWidget(drag_label)
        
        # Word Editor Workspace (Center - Index 1)
        self.word_editor = WordEditorWorkspace()
        self.word_editor.request_edit_word.connect(self.on_save_docx)
        self.word_editor.text_editor.cursorPositionChanged.connect(self.update_properties_from_editor)
        self.stacked_widget.addWidget(self.startup_widget)
        self.stacked_widget.addWidget(self.word_editor)
        
        self.setCentralWidget(self.stacked_widget)

    def update_properties_from_editor(self):
        cursor = self.word_editor.text_editor.textCursor()
        
        class MockTextObject:
            def __init__(self, text, font, size, color):
                self.type = "text"
                self.bbox = (0, 0, 0, 0)
                self.text = text
                self.font = font
                self.font_size = size
                self.color = color

        text = cursor.selectedText() if cursor.hasSelection() else ""
        fmt = cursor.charFormat()
        font = fmt.font().family()
        size = fmt.font().pointSizeF()
        if size <= 0: size = fmt.font().pixelSize()
        color = fmt.foreground().color()
        color_tuple = (color.red(), color.green(), color.blue())
        
        obj = MockTextObject(text, font, size, color_tuple)
        self.prop_panel.set_selected_objects([obj])


    def create_status_bar(self):
        self.status = QStatusBar()
        self.setStatusBar(self.status)
        self.status.showMessage("Ready")

    def on_about(self):
        dialog = AboutDialog(self)
        dialog.exec()
        
    def on_export_diagnostic(self):
        file_path, _ = QFileDialog.getSaveFileName(self, "Export Diagnostic", "diagnostics.zip", "Zip Files (*.zip)")
        if file_path:
            success = DiagnosticManager.export_diagnostics(file_path)
            if success:
                QMessageBox.information(self, "Thành công", f"Đã xuất Diagnostic Package tại:\n{file_path}")
            else:
                QMessageBox.critical(self, "Lỗi", "Không thể xuất Diagnostic Package. Vui lòng kiểm tra quyền ghi.")

    def on_open_pdf(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Mở tài liệu", "", "PDF Files (*.pdf);;Images (*.png *.jpg *.jpeg *.bmp)"
        )
        if not file_path:
            return

        logger.info(f"Đang mở file: {file_path}")
        self.status.showMessage("Đang tải tài liệu...")
        
        if file_path.lower().endswith('.pdf'):
            self.current_pdf_path = file_path # Lưu lại path để dùng cho PerfectExporter
            
            self.status.showMessage("Đang tạo bản xem trước nháp...")
            QApplication.processEvents() # Cập nhật UI ngay lập tức
            
            document = PDFAnalyzer.analyze_file(file_path)
            html_content = HTMLRenderer.render(document)
            self.word_editor.set_html(html_content)
            
            # Cập nhật Properties Panel
            self.properties_panel.update_info(document)
            
            self.stacked_widget.setCurrentIndex(1)
            
            # Hide unnecessary UI elements when in Word editor mode
            self.editor_toolbar.hide() 
            self.action_scan.setVisible(False)
            self.action_ocr.setVisible(False)
            if hasattr(self, 'engine_selector'):
                self.engine_selector.setVisible(False)
            if hasattr(self, 'lang_selector'):
                self.lang_selector.setVisible(False)
                
            self.right_dock.show() # Hiển thị lại Properties
            self.left_dock.show() # Hiển thị Thumbnail
            
            self.status.showMessage("Chuyển đổi hoàn tất.")
        else:
            # Handle Image directly
            pass

    def on_save_docx(self):
        if not hasattr(self, 'current_pdf_path') or not self.current_pdf_path:
            QMessageBox.warning(self, "Cảnh báo", "Vui lòng mở một file PDF trước.")
            return

        from ui.export_dialog import ExportDialog, ExportMode
        from PySide6.QtWidgets import QDialog
        dialog = ExportDialog(self)
        if dialog.exec() != QDialog.Accepted:
            return
            
        mode = dialog.get_selected_mode()

        if mode == ExportMode.WORD_NATIVE:
            from core.office_engine.office_detector import check_word
            if not check_word():
                QMessageBox.critical(
                    self, "Lỗi", 
                    "Microsoft Word chưa được cài đặt hoặc không thể truy cập.\n\nVui lòng cài đặt Office 2013 trở lên để chỉnh sửa PDF như tài liệu Word."
                )
                return

            file_path, _ = QFileDialog.getSaveFileName(self, "Lưu file Word (Giữ nguyên Layout)", "", "Word Document (*.docx)")
            if not file_path: return
            
            self.status.showMessage("Đang yêu cầu Microsoft Word convert PDF. Vui lòng chờ...")
            
            # Hiển thị cửa sổ chờ (Progress Dialog)
            from PySide6.QtWidgets import QProgressDialog
            self.progress_dialog = QProgressDialog("Đang gọi Microsoft Word xử lý PDF.\nQuá trình này có thể mất vài phút với các file lớn hoặc phức tạp.\n\nVui lòng chờ trong giây lát...", None, 0, 0, self)
            self.progress_dialog.setWindowTitle("Đang Convert sang Word...")
            self.progress_dialog.setWindowModality(Qt.WindowModal)
            self.progress_dialog.setCancelButton(None)
            self.progress_dialog.setMinimumDuration(0)
            self.progress_dialog.show()
            
            # Chạy logic Convert trên một Thread khác để không treo UI
            self.worker = WordConvertWorker(self.current_pdf_path, file_path)
            self.worker.finished.connect(self.on_convert_finished)
            self.worker.start()
            
        elif mode == ExportMode.CLEAN_TEXT:
            file_path, _ = QFileDialog.getSaveFileName(self, "Lưu file Word (Clean Text)", "", "Word Document (*.docx)")
            if not file_path: return
            
            self.status.showMessage("Đang xuất Clean Text...")
            from core.exporters.word_exporter import WordExporter
            success = WordExporter.export_from_document(self.word_editor.get_document(), file_path)
            if success:
                self.status.showMessage("Xuất Word thành công.")
                from core.office_engine.word_launcher import open_docx
                open_docx(file_path)
            else:
                QMessageBox.critical(self, "Lỗi", "Đã xảy ra lỗi khi xuất file Word.")
                self.status.showMessage("Lỗi xuất Word.")

    def on_convert_finished(self, success, file_path):
        self.progress_dialog.close()
        self.worker.deleteLater()
        
        if success:
            from core.exporters.word_exporter import WordExporter
            result = WordExporter.validate_docx(file_path)
            
            if not result.valid:
                warning_msg = (
                    f"Cảnh báo: Phát hiện các thành phần văn bản lồng nhau.\n"
                    f"Số lượng đối tượng nổi (Floating objects): {result.drawing_count}\n"
                    f"Số lượng hộp văn bản (Text boxes): {result.textbox_count}\n"
                    f"Mức độ rủi ro: Cao (Điểm rủi ro: {result.risk_score})\n\n"
                    f"Khuyến nghị: Sử dụng chế độ 'Word Nội dung (Làm sạch Text)' cho tài liệu này."
                )
                QMessageBox.warning(self, "Cảnh báo Rủi ro Bố cục", warning_msg)

            self.status.showMessage("Convert Word hoàn tất.")
            from core.office_engine.word_launcher import open_docx
            open_docx(file_path)
        else:
            QMessageBox.critical(self, "Lỗi", "Đã xảy ra lỗi khi yêu cầu Microsoft Word xử lý file.")
            self.status.showMessage("Lỗi convert Word.")

    def on_pdf_error(self, err_msg):
        self.status.showMessage("Lỗi mở PDF")
        QMessageBox.critical(self, "Lỗi PDF", f"Không thể mở PDF:\n{err_msg}")
        
    def on_annotation_drawn(self, page_num, qt_rect):
        if not self.ann_manager:
            return
            
        # Chuyển đổi toạ độ từ Qt sang PDF
        scale = self.pdf_viewer.zoom_factor
        page_width, page_height = 595.0, 842.0 # Giả định A4 nếu không load từ doc
        if self.ann_manager.doc and page_num < self.ann_manager.doc.page_count:
            page = self.ann_manager.doc.load_page(page_num)
            page_width, page_height = page.rect.width, page.rect.height
            
        pdf_rect = CoordinateConverter.qt_to_pdf(qt_rect, page_width, page_height, scale)
        
        ann_type = AnnotationType.HIGHLIGHT if self.pdf_viewer.tool_mode == "HIGHLIGHT" else AnnotationType.COMMENT
        ann = Annotation(ann_type, page_num, pdf_rect)
        
        # Dùng Command Pattern
        cmd = AddAnnotationCommand(self.ann_manager, ann)
        self.cmd_manager.execute(cmd)
        
        # Cập nhật UI
        self.ann_panel.add_annotation(ann)
        self.pdf_viewer.display_pdf() # Render lại để thấy annotation trên PDF
        
    def on_annotation_deleted(self, ann: Annotation):
        cmd = DeleteAnnotationCommand(self.ann_manager, ann)
        self.cmd_manager.execute(cmd)
        self.ann_panel.remove_annotation(ann)
        self.pdf_viewer.display_pdf()
        
    def on_annotation_double_clicked(self, ann: Annotation):
        # Jump tới trang chứa annotation
        if self.pdf_viewer.current_page != ann.page_number:
            self.pdf_viewer.current_page = ann.page_number
            self.pdf_viewer.display_pdf()
        self.status.showMessage(f"Nhảy đến chú thích ở trang {ann.page_number + 1}")

    def on_selection_changed(self, objs):
        self.right_tabs.setCurrentWidget(self.prop_panel)
        self.prop_panel.set_selected_objects(objs)
        
    def on_apply_text_edit(self, old_obj, new_text):
        if not self.pdf_viewer.engine.doc:
            return
            
        cmd = EditTextCommand(self.pdf_viewer.engine.doc, old_obj, new_text)
        self.cmd_manager.execute(cmd)
        
        self.pdf_viewer.display_pdf()
        self.status.showMessage("Đã thay đổi Text Object.")

    def on_apply_transform(self, obj, new_bbox):
        if not self.pdf_viewer.engine.doc: return
        cmd = TransformObjectCommand(self.pdf_viewer.engine.doc, obj, obj.bbox, new_bbox)
        self.cmd_manager.execute(cmd)
        self.pdf_viewer.display_pdf()
        self.status.showMessage("Đã thay đổi kích thước/vị trí Object.")
        
    def on_apply_replace_image(self, obj, new_image_path):
        if not self.pdf_viewer.engine.doc: return
        # old_image_path ta nên có cơ chế extract ảnh cũ ra file temp, ở đây truyền "" để minh họa
        cmd = ReplaceImageCommand(self.pdf_viewer.engine.doc, obj, "", new_image_path)
        self.cmd_manager.execute(cmd)
        self.pdf_viewer.display_pdf()
        self.status.showMessage("Đã thay thế Image Object.")
        
    def on_apply_delete_multiple(self, objs):
        if not self.pdf_viewer.engine.doc: return
        
        if len(objs) == 1:
            cmd = DeletePDFObjectCommand(self.pdf_viewer.engine.doc, objs[0])
            self.cmd_manager.execute(cmd)
        else:
            macro = MacroCommand(f"Delete {len(objs)} objects")
            for obj in objs:
                macro.add_command(DeletePDFObjectCommand(self.pdf_viewer.engine.doc, obj))
            self.cmd_manager.execute(macro)
            
        self.pdf_viewer.selection_manager.clear()
        self.pdf_viewer.display_pdf()
        self.status.showMessage(f"Đã xóa {len(objs)} Object.")
        
    def on_apply_alignment(self, align_type):
        if not self.pdf_viewer.engine.doc: return
        objs = self.pdf_viewer.selection_manager.get_selected()
        if len(objs) < 2: return
        
        macro = None
        if align_type == 'left':
            macro = AlignmentManager.align_left(self.pdf_viewer.engine.doc, objs)
        elif align_type == 'center':
            macro = AlignmentManager.align_center(self.pdf_viewer.engine.doc, objs)
        elif align_type == 'right':
            macro = AlignmentManager.align_right(self.pdf_viewer.engine.doc, objs)
        elif align_type == 'distribute':
            macro = AlignmentManager.distribute_vertical(self.pdf_viewer.engine.doc, objs)
            
        if macro and len(macro.commands) > 0:
            self.cmd_manager.execute(macro)
            self.pdf_viewer.display_pdf()
            self.status.showMessage(f"Đã thực hiện Alignment: {align_type}")
            self._update_recovery()
        else:
            self.status.showMessage("Không có thay đổi nào để align.")

    def on_undo(self):
        self.cmd_manager.undo()
        self.pdf_viewer.display_pdf()
        self.status.showMessage("Undo thành công.")
        self._update_recovery()
        
    def on_redo(self):
        self.cmd_manager.redo()
        self.pdf_viewer.display_pdf()
        self.status.showMessage("Redo thành công.")
        self._update_recovery()
        
    def _update_recovery(self):
        if self.recovery_manager and self.session_manager.current_session:
            # Ghi nhận trạng thái để Auto Save
            self.recovery_manager.update_state(
                self.session_manager.current_session.id,
                self.session_manager.current_session.source_filepath,
                self.pdf_viewer.current_page,
                len(self.cmd_manager.undo_stack)
            )
        
    def on_save_pdf(self):
        if not self.ann_manager or not self.pdf_viewer.engine.doc:
            return
            
        # Lấy file đang mở giả lập path save
        if self.session_manager.current_session:
            workspace = self.session_manager.current_session.workspace_root
            export_path = os.path.join(workspace, "export", "final.pdf")
            json_path = os.path.join(workspace, "annotation", "annotation.json")
            
            # Tạo thư mục annotation nếu chưa có
            os.makedirs(os.path.dirname(json_path), exist_ok=True)
            
            PDFSaveService.export_pdf(self.pdf_viewer.engine.doc, export_path)
            PDFSaveService.save_annotations_json(self.ann_panel.annotations, json_path)
            
            self.status.showMessage(f"Đã lưu PDF: {export_path}")
            QMessageBox.information(self, "Save", f"Đã lưu PDF thành công tại:\n{export_path}")


    def on_scan_dialog(self):
        dialog = ScannerDialog(self)
        dialog.scan_completed.connect(self.on_scan_completed)
        dialog.exec()

    def on_scan_completed(self, document):
        # Chuyển ảnh đầu tiên sang OCR như luồng Phase 4
        if document.get_page_count() > 0:
            first_page = document.pages[0]
            logger.info(f"Chuẩn bị OCR cho file ảnh scan: {first_page.image_path}")
            
            self.right_tabs.setCurrentWidget(self.ocr_panel)
            self.ocr_panel.set_loading(True, "Đang khởi tạo OCR Worker cho bản scan...")
            
            lang = "vi" if self.lang_selector.currentText() == "Vietnamese" else "en"
            self.ocr_worker = OCRWorker(first_page.image_path, lang=lang)
            self.ocr_worker.progress.connect(lambda msg: self.ocr_panel.set_loading(True, msg))
            self.ocr_worker.finished.connect(self.on_ocr_finished)
            self.ocr_worker.error.connect(self.on_ocr_error)
            self.ocr_worker.start()

    def on_ocr(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Chọn ảnh để OCR", "", "Images (*.png *.jpg *.jpeg *.bmp)"
        )
        if not file_path:
            return

        logger.info(f"Đã chọn file: {file_path}")
        self.right_tabs.setCurrentWidget(self.ocr_panel)
        self.ocr_panel.set_loading(True, "Đang khởi tạo OCR Worker...")
        
        # Khởi chạy OCR worker
        lang = "vi" if self.lang_selector.currentText() == "Vietnamese" else "en"
        self.ocr_worker = OCRWorker(file_path, lang=lang)
        self.ocr_worker.progress.connect(lambda msg: self.ocr_panel.set_loading(True, msg))
        self.ocr_worker.finished.connect(self.on_ocr_finished)
        self.ocr_worker.error.connect(self.on_ocr_error)
        self.ocr_worker.start()

    def on_save_word(self):
        if not hasattr(self, 'last_ocr_page') or not self.last_ocr_page:
            QMessageBox.warning(self, "Cảnh báo", "Vui lòng thực hiện OCR trước khi lưu ra Word.")
            return
            
        file_path, _ = QFileDialog.getSaveFileName(self, "Lưu file Word", "", "Word Documents (*.docx)")
        if file_path:
            from core.exporters.word_exporter import WordExporter
            from models.document import DocumentText
            
            doc_text = DocumentText()
            doc_text.add_page(self.last_ocr_page)
            
            success = WordExporter.export_to_docx(doc_text, file_path)
            if success:
                QMessageBox.information(self, "Thành công", f"Đã lưu Word tại:\n{file_path}")
            else:
                QMessageBox.critical(self, "Lỗi", "Đã xảy ra lỗi khi lưu file Word. Xem log để biết chi tiết.")

    def on_ocr_finished(self, page_result):
        self.last_ocr_page = page_result
        self.ocr_panel.display_result(page_result)
        QMessageBox.information(self, "OCR", f"Hoàn tất OCR. Tìm thấy {len(page_result.blocks)} blocks.")
        
    def on_ocr_error(self, err_msg):
        self.ocr_panel.set_loading(False, "Lỗi OCR!")
        QMessageBox.critical(self, "OCR Lỗi", f"Có lỗi xảy ra:\n{err_msg}")

    def on_compare(self):
        file1, _ = QFileDialog.getOpenFileName(self, "Chọn File Gốc", "", "Tài liệu (*.pdf *.docx)")
        if not file1: return
        file2, _ = QFileDialog.getOpenFileName(self, "Chọn File Thay đổi", "", "Tài liệu (*.pdf *.docx)")
        if not file2: return
        
        self.right_tabs.setCurrentWidget(self.compare_panel)
        self.compare_panel.start_compare(file1, file2)

