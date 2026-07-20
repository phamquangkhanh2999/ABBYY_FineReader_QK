from PySide6.QtCore import QObject, Signal
from models.pdf_object import PDFObject
from typing import List

class SelectionManager(QObject):
    selection_changed = Signal(list) # Trả về List[PDFObject]

    def __init__(self):
        super().__init__()
        self.selected_objects: List[PDFObject] = []

    def select(self, obj: PDFObject):
        self.selected_objects = [obj]
        self.selection_changed.emit(self.selected_objects)

    def add(self, obj: PDFObject):
        if obj not in self.selected_objects:
            self.selected_objects.append(obj)
            self.selection_changed.emit(self.selected_objects)

    def remove(self, obj: PDFObject):
        if obj in self.selected_objects:
            self.selected_objects.remove(obj)
            self.selection_changed.emit(self.selected_objects)

    def toggle(self, obj: PDFObject):
        if obj in self.selected_objects:
            self.remove(obj)
        else:
            self.add(obj)

    def select_multiple(self, objs: List[PDFObject]):
        self.selected_objects = objs.copy()
        self.selection_changed.emit(self.selected_objects)

    def clear(self):
        if self.selected_objects:
            self.selected_objects.clear()
            self.selection_changed.emit(self.selected_objects)

    def count(self) -> int:
        return len(self.selected_objects)
        
    def get_selected(self) -> List[PDFObject]:
        return self.selected_objects.copy()
