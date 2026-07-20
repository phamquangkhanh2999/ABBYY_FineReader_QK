from abc import ABC, abstractmethod
from typing import List
from models.scanner_settings import ScannerSettings

class ScannerEngine(ABC):
    @abstractmethod
    def get_devices(self) -> List[str]:
        """Trả về danh sách các máy scan khả dụng."""
        pass

    @abstractmethod
    def connect(self, device_id: str) -> bool:
        """Kết nối với máy scan."""
        pass

    @abstractmethod
    def scan(self, settings: ScannerSettings) -> str:
        """Thực hiện scan 1 trang và trả về đường dẫn ảnh vừa lưu."""
        pass

    @abstractmethod
    def cancel(self):
        """Hủy quá trình scan."""
        pass
        
    @abstractmethod
    def disconnect(self):
        """Ngắt kết nối."""
        pass
