import subprocess
import os
from utils.logger import logger

def open_docx(path: str):
    """
    Mở file bằng ứng dụng mặc định của hệ điều hành.
    Trên Windows, thường là Microsoft Word.
    """
    if not os.path.exists(path):
        logger.error(f"File không tồn tại để mở: {path}")
        return False
        
    try:
        if os.name == 'nt': # Windows
            subprocess.Popen(["start", "", path], shell=True)
        else:
            # Fallback MacOS/Linux
            import sys
            if sys.platform == 'darwin':
                subprocess.Popen(["open", path])
            else:
                subprocess.Popen(["xdg-open", path])
        return True
    except Exception as e:
        logger.error(f"Lỗi khi mở file DOCX: {e}")
        return False
