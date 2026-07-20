from PySide6.QtCore import QThread, Signal
from core.compare_engine import CompareEngine
from models.compare_result import CompareResult
from utils.logger import logger
import traceback

class CompareWorker(QThread):
    progress = Signal(str, int)
    finished = Signal(CompareResult)
    error = Signal(str)

    def __init__(self, file1: str, file2: str):
        super().__init__()
        self.file1 = file1
        self.file2 = file2

    def run(self):
        try:
            self.progress.emit("Đang trích xuất và chuẩn hóa tài liệu...", 20)
            
            # Quá trình so sánh
            self.progress.emit("Đang chạy thuật toán so sánh...", 50)
            result = CompareEngine.compare(self.file1, self.file2)
            
            self.progress.emit("Hoàn tất!", 100)
            self.finished.emit(result)
        except Exception as e:
            logger.error(f"Lỗi khi compare trong worker: {e}\n{traceback.format_exc()}")
            self.error.emit(str(e))
