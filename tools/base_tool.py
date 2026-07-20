from abc import ABC, abstractmethod
from PySide6.QtGui import QMouseEvent
from PySide6.QtWidgets import QGraphicsView

class BaseTool(ABC):
    def __init__(self, viewer: QGraphicsView):
        self.viewer = viewer

    @abstractmethod
    def activate(self):
        """Được gọi khi tool được chọn"""
        pass

    @abstractmethod
    def deactivate(self):
        """Được gọi khi tool bị bỏ chọn"""
        pass

    @abstractmethod
    def mouse_press(self, event: QMouseEvent):
        pass

    @abstractmethod
    def mouse_move(self, event: QMouseEvent):
        pass

    @abstractmethod
    def mouse_release(self, event: QMouseEvent):
        pass
