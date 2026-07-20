import logging
import os
import sys
from logging.handlers import RotatingFileHandler
from config.app_config import APP_NAME

class AppLogger:
    _instance = None
    
    @classmethod
    def get_logger(cls, name="APP"):
        if cls._instance is None:
            cls._instance = cls._setup_loggers()
        return logging.getLogger(name)
        
    @classmethod
    def _setup_loggers(cls):
        log_dir = os.path.join(os.environ.get("APPDATA", ""), APP_NAME, "logs")
        if not os.path.exists(log_dir):
            os.makedirs(log_dir)
            
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        
        def setup_specific_logger(logger_name, log_file, level=logging.INFO):
            l = logging.getLogger(logger_name)
            l.setLevel(level)
            # Không thêm handler nếu đã có (tránh duplicate trong dev mode khi hot reload)
            if not l.handlers:
                file_handler = RotatingFileHandler(os.path.join(log_dir, log_file), maxBytes=5*1024*1024, backupCount=2, encoding='utf-8')
                file_handler.setFormatter(formatter)
                l.addHandler(file_handler)
                
                # Chỉ xuất ra console đối với APP (hoặc trong dev mode)
                if logger_name == "APP":
                    console_handler = logging.StreamHandler(sys.stdout)
                    console_handler.setFormatter(formatter)
                    l.addHandler(console_handler)
            return l

        setup_specific_logger("APP", "app.log")
        setup_specific_logger("ERROR", "error.log", logging.ERROR)
        setup_specific_logger("OCR", "ocr.log")
        setup_specific_logger("PDF", "pdf.log")
        
        return True

logger = AppLogger.get_logger("APP")
error_logger = AppLogger.get_logger("ERROR")
ocr_logger = AppLogger.get_logger("OCR")
pdf_logger = AppLogger.get_logger("PDF")
