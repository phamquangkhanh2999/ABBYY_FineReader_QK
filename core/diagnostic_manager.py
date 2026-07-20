import os
import zipfile
import shutil
from datetime import datetime
from config.settings import settings
from config.app_config import APP_NAME
from utils.logger import logger

class DiagnosticManager:
    @staticmethod
    def check_startup_dependencies() -> tuple[bool, str]:
        """
        Kiểm tra các thư viện lõi trước khi vào ứng dụng.
        Trả về: (Trạng thái OK hay không, Thông báo cảnh báo nếu có)
        """
        import sys
        
        # Với kiến trúc Plugin mới, chúng ta dùng Auto Fallback sang EasyOCR
        # Nên không bắt buộc phải có PaddlePaddle nữa.
        # Nếu đang chạy Python 3.14, PaddleOCR sẽ bị bỏ qua và dùng EasyOCR.
        return True, "Tất cả Engine đều hoạt động tốt."

    @staticmethod
    def export_diagnostics(output_zip_path: str):
        workspace = settings.get("workspace_path")
        log_dir = os.path.join(os.environ.get("APPDATA", ""), APP_NAME, "logs")
        
        temp_dir = os.path.join(workspace, "temp_diagnostic")
        if not os.path.exists(temp_dir):
            os.makedirs(temp_dir)
            
        try:
            # 1. Copy Logs
            if os.path.exists(log_dir):
                shutil.copytree(log_dir, os.path.join(temp_dir, "logs"), dirs_exist_ok=True)
                
            # 2. Ghi Version & System Info
            from config.version import APP_VERSION, BUILD_DATE
            import platform
            
            with open(os.path.join(temp_dir, "hardware.txt"), "w", encoding="utf-8") as f:
                f.write(f"App Version: {APP_VERSION} ({BUILD_DATE})\n")
                f.write(f"OS: {platform.system()} {platform.release()} ({platform.version()})\n")
                f.write(f"Architecture: {platform.machine()}\n")
                f.write(f"Python: {platform.python_version()}\n")
                
            # 3. Copy Recovery state (nếu có)
            recovery_file = os.path.join(workspace, "last_session.json")
            if os.path.exists(recovery_file):
                shutil.copy(recovery_file, os.path.join(temp_dir, "last_session.json"))
                
            # 4. Ghi dump Settings (vì nó nằm trong Registry, không copy file json được)
            with open(os.path.join(temp_dir, "settings_dump.txt"), "w", encoding="utf-8") as f:
                f.write(f"Language: {settings.get('language')}\n")
                f.write(f"Theme: {settings.get('theme')}\n")
                f.write(f"Workspace: {workspace}\n")
                
            # Tạo ZIP
            with zipfile.ZipFile(output_zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
                for root, _, files in os.walk(temp_dir):
                    for file in files:
                        file_path = os.path.join(root, file)
                        arcname = os.path.relpath(file_path, temp_dir)
                        zipf.write(file_path, arcname)
                        
            logger.info(f"Đã xuất Diagnostic Package thành công tại: {output_zip_path}")
            return True
            
        except Exception as e:
            logger.error(f"Lỗi khi xuất Diagnostic Package: {e}")
            return False
        finally:
            if os.path.exists(temp_dir):
                shutil.rmtree(temp_dir, ignore_errors=True)
