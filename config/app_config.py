from config.version import APP_VERSION, BUILD_DATE
import os

APP_NAME = "OCR PDF Pro"
COMPANY_NAME = "QK Soft"

# Các thư mục mặc định
DEFAULT_WORKSPACE = os.path.join(os.environ.get("APPDATA", ""), APP_NAME, "workspace")
DEFAULT_MODELS_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "models")

SUPPORTED_LANGUAGES = ["vi", "en"]
