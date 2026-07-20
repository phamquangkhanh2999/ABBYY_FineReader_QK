from core.scanner_engine import ScannerEngine
from models.scanner_settings import ScannerSettings
from typing import List
from utils.logger import logger
import time
import os
import numpy as np
import cv2

class MockScanner(ScannerEngine):
    def __init__(self):
        self.device_id = ""
        self.temp_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "tests", "temp_scan")
        os.makedirs(self.temp_dir, exist_ok=True)
        
    def get_devices(self) -> List[str]:
        return ["Mock Scanner 1", "Mock Scanner ADF"]

    def connect(self, device_id: str) -> bool:
        logger.info(f"Mock: Connected to {device_id}")
        self.device_id = device_id
        return True

    def scan(self, settings: ScannerSettings) -> str:
        logger.info(f"Mock: Scanning page... DPI={settings.dpi}, Mode={settings.color_mode}")
        time.sleep(1.5) # Giả lập thời gian scan phần cứng
        
        # Tạo một ảnh rỗng có chữ giả lập
        img = np.ones((1000, 800, 3), dtype=np.uint8) * 255
        cv2.putText(img, "Mock Scanned Document", (100, 100), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 0), 2)
        cv2.putText(img, f"DPI: {settings.dpi}", (100, 150), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 0), 2)
        
        out_path = os.path.join(self.temp_dir, f"mock_scan_{time.time()}.png")
        cv2.imwrite(out_path, img)
        return out_path

    def cancel(self):
        logger.info("Mock: Canceled")

    def disconnect(self):
        logger.info("Mock: Disconnected")
