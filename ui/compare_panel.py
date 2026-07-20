from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QSplitter, QTextBrowser, 
    QToolBar, QLabel, QMessageBox, QFileDialog, QPushButton
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QAction
from models.compare_result import CompareResult
from workers.compare_worker import CompareWorker
from utils.logger import logger

class ComparePanel(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.result = None
        self.setup_ui()

    def setup_ui(self):
        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(0, 0, 0, 0)
        
        # Toolbar
        self.toolbar = QToolBar("Compare Tools")
        self.action_prev = QAction("Previous Change", self)
        self.action_next = QAction("Next Change", self)
        self.action_export = QAction("Export Report", self)
        
        self.action_prev.triggered.connect(self.on_prev_change)
        self.action_next.triggered.connect(self.on_next_change)
        self.action_export.triggered.connect(self.on_export_report)
        
        self.toolbar.addAction(self.action_prev)
        self.toolbar.addAction(self.action_next)
        
        self.lbl_changes = QLabel("Changes: 0/0")
        self.toolbar.addWidget(self.lbl_changes)
        
        self.toolbar.addSeparator()
        self.toolbar.addAction(self.action_export)
        
        self.layout.addWidget(self.toolbar)

        # Status / Loading
        self.lbl_status = QLabel("Chọn 2 file để so sánh.")
        self.lbl_status.setAlignment(Qt.AlignCenter)
        self.layout.addWidget(self.lbl_status)

        # Splitter Side-by-Side
        self.splitter = QSplitter(Qt.Horizontal)
        
        self.browser_original = QTextBrowser()
        self.browser_original.setPlaceholderText("File Gốc")
        
        self.browser_modified = QTextBrowser()
        self.browser_modified.setPlaceholderText("File Sửa đổi")
        
        # Sync Scroll
        self.browser_original.verticalScrollBar().valueChanged.connect(self.browser_modified.verticalScrollBar().setValue)
        self.browser_modified.verticalScrollBar().valueChanged.connect(self.browser_original.verticalScrollBar().setValue)
        
        self.splitter.addWidget(self.browser_original)
        self.splitter.addWidget(self.browser_modified)
        
        self.layout.addWidget(self.splitter)

    def start_compare(self, file1: str, file2: str):
        self.lbl_status.setText("Đang so sánh...")
        self.browser_original.clear()
        self.browser_modified.clear()
        
        self.worker = CompareWorker(file1, file2)
        self.worker.progress.connect(self.on_progress)
        self.worker.finished.connect(self.on_finished)
        self.worker.error.connect(self.on_error)
        self.worker.start()

    def on_progress(self, msg: str, val: int):
        self.lbl_status.setText(f"{msg} ({val}%)")

    def on_error(self, msg: str):
        self.lbl_status.setText("Lỗi Compare")
        QMessageBox.critical(self, "Lỗi So Sánh", msg)

    def on_finished(self, result: CompareResult):
        self.lbl_status.setText("So sánh hoàn tất.")
        self.result = result
        self.render_result()

    def render_result(self):
        # Render HTML to text browsers
        html_orig = ""
        html_mod = ""
        
        changes_count = 0
        
        for block in self.result.diff_blocks:
            if block.status == 'unchanged':
                html_orig += f"<span>{block.old_text}</span> "
                html_mod += f"<span>{block.new_text}</span> "
            elif block.status == 'added':
                changes_count += 1
                html_mod += f"<span style='background-color: #c8e6c9; color: #1b5e20;' id='change_{changes_count}'>{block.new_text}</span> "
            elif block.status == 'removed':
                changes_count += 1
                html_orig += f"<span style='background-color: #ffcdd2; color: #b71c1c; text-decoration: line-through;' id='change_{changes_count}'>{block.old_text}</span> "
            elif block.status == 'modified':
                changes_count += 1
                html_orig += f"<span style='background-color: #ffcdd2; color: #b71c1c; text-decoration: line-through;' id='change_{changes_count}'>{block.old_text}</span> "
                html_mod += f"<span style='background-color: #c8e6c9; color: #1b5e20;' id='change_{changes_count}'>{block.new_text}</span> "

        self.browser_original.setHtml(html_orig)
        self.browser_modified.setHtml(html_mod)
        self.total_changes = changes_count
        self.current_change = 0
        self.update_change_label()

    def update_change_label(self):
        if hasattr(self, 'total_changes'):
            self.lbl_changes.setText(f"Changes: {self.current_change}/{self.total_changes}")

    def on_prev_change(self):
        if hasattr(self, 'total_changes') and self.current_change > 1:
            self.current_change -= 1
            self.update_change_label()
            # Thực tế sẽ dùng text cursor hoặc scrollToAnchor(f"change_{self.current_change}")

    def on_next_change(self):
        if hasattr(self, 'total_changes') and self.current_change < self.total_changes:
            self.current_change += 1
            self.update_change_label()
            # Thực tế sẽ dùng text cursor hoặc scrollToAnchor

    def on_export_report(self):
        QMessageBox.information(self, "Export", "Chức năng xuất báo cáo sẽ được thêm ở Phase tiếp theo.")
