import win32com.client
from utils.logger import logger

def check_word():
    """
    Kiểm tra xem Microsoft Word có được cài đặt trên máy không.
    Sử dụng COM Automation.
    """
    try:
        word = win32com.client.Dispatch("Word.Application")
        word.Quit()
        return True
    except Exception as e:
        logger.warning(f"Không tìm thấy Microsoft Word: {e}")
        return False
