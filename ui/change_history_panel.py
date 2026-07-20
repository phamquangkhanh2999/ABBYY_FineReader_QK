from PySide6.QtWidgets import QWidget, QVBoxLayout, QListWidget, QListWidgetItem, QLabel
from core.change_tracker import ChangeTracker

class ChangeHistoryPanel(QWidget):
    def __init__(self, tracker: ChangeTracker, parent=None):
        super().__init__(parent)
        self.tracker = tracker
        self.setup_ui()
        self.tracker.cmd_manager.add_listener(self.update_list)

    def setup_ui(self):
        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(5, 5, 5, 5)
        
        self.layout.addWidget(QLabel("<b>Change History</b>"))
        
        self.list_widget = QListWidget()
        self.layout.addWidget(self.list_widget)

    def update_list(self, command, action):
        self.list_widget.clear()
        for record in self.tracker.get_history():
            item = QListWidgetItem(f"[{record.action}] {record.description}")
            self.list_widget.addItem(item)
        
        self.list_widget.scrollToBottom()
