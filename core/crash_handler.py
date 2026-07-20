import sys
import traceback
from utils.logger import logger
from core.recovery_manager import RecoveryManager

class CrashHandler:
    @staticmethod
    def setup(recovery_manager: RecoveryManager):
        def global_exception_handler(exc_type, exc_value, exc_traceback):
            logger.error("CRASH DETECTED! Unhandled exception:")
            logger.error("".join(traceback.format_exception(exc_type, exc_value, exc_traceback)))
            
            # Lưu trạng thái trước khi thoát
            try:
                logger.info("Attempting to dump recovery state...")
                recovery_manager.save_state()
            except Exception as e:
                logger.error(f"Failed to dump recovery state: {e}")
                
            # Đảm bảo thoát với mã lỗi
            sys.exit(1)
            
        sys.excepthook = global_exception_handler
