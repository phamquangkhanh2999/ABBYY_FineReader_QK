from core.scanner_engine import ScannerEngine
from models.scanner_settings import ScannerSettings
from typing import List
from utils.logger import logger

class TwainScanner(ScannerEngine):
    def __init__(self):
        self.device = None
        self.device_id = ""

    def get_devices(self) -> List[str]:
        logger.info("TWAIN: Đang quét danh sách thiết bị...")
        return ["TWAIN Scanner 1", "TWAIN Scanner 2"]

    def connect(self, device_id: str) -> bool:
        logger.info(f"TWAIN: Kết nối với thiết bị {device_id}")
        self.device_id = device_id
        return True

    def scan(self, settings: ScannerSettings) -> str:
        logger.info(f"TWAIN: Đang scan trang với setting: DPI={settings.dpi}, Color={settings.color_mode}")
        return ""

    def cancel(self):
        logger.info("TWAIN: Đã huỷ scan")

    def disconnect(self):
        logger.info("TWAIN: Đã ngắt kết nối")
        self.device = None
