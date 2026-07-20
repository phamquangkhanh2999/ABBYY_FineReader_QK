from PySide6.QtCore import QSettings
from config.app_config import APP_NAME, COMPANY_NAME, DEFAULT_WORKSPACE

class AppSettings:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._init_settings()
        return cls._instance

    def _init_settings(self):
        # Lưu settings vào Registry: HKEY_CURRENT_USER\Software\QK Soft\OCR PDF Pro
        self.settings = QSettings(COMPANY_NAME, APP_NAME)
        
        # Thiết lập giá trị mặc định nếu chưa có
        if not self.settings.contains("language"):
            self.settings.setValue("language", "vi")
        if not self.settings.contains("theme"):
            self.settings.setValue("theme", "light")
        if not self.settings.contains("workspace_path"):
            self.settings.setValue("workspace_path", DEFAULT_WORKSPACE)

    def get(self, key, default=None):
        return self.settings.value(key, default)

    def set(self, key, value):
        self.settings.setValue(key, value)
        self.settings.sync()

settings = AppSettings()
