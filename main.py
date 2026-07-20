import sys
import os
import time
from PySide6.QtWidgets import QApplication
from ui.main_window import MainWindow
from ui.splash_screen import AppSplashScreen
from config.settings import settings
from config.version import APP_VERSION
from database.migration_manager import MigrationManager
from core.crash_handler import CrashHandler
from core.recovery_manager import RecoveryManager
from utils.logger import logger

def main():
    logger.info(f"Khởi động ứng dụng OCR PDF Pro v{APP_VERSION}...")
    
    app = QApplication(sys.argv)
    
    # 1. Khởi tạo & Hiển thị Splash Screen
    splash = AppSplashScreen()
    splash.show()
    app.processEvents() # Ép giao diện vẽ ngay lập tức
    
    # 2. Chạy Database Migrations
    splash.show_message("Initializing database...")
    app.processEvents()
    logger.info("Đang kiểm tra Database Migrations...")
    MigrationManager().run_migrations()
    
    # 3. Thiết lập Recovery & Crash Handler
    splash.show_message("Initializing crash recovery system...")
    app.processEvents()
    recovery_mgr = RecoveryManager()
    CrashHandler.setup(recovery_mgr)
    
    # 4. Nạp OCR Engine & Models (Tượng trưng hoặc Load thật nếu cần)
    splash.show_message("Loading OCR engine...")
    app.processEvents()
    # Nếu OCR load lâu, đây là lúc Splash screen phát huy tác dụng
    # Giả lập hoặc đợi các worker khởi tạo nếu có
    
    # 5. Kiểm tra tính toàn vẹn của Môi trường
    splash.show_message("Đang kiểm tra môi trường AI (OCR Engine)...")
    app.processEvents()
    
    from core.diagnostic_manager import DiagnosticManager
    is_ok, warning_msg = DiagnosticManager.check_startup_dependencies()
    if not is_ok:
        logger.warning(f"Startup check failed: {warning_msg}")
        from PySide6.QtWidgets import QMessageBox
        QMessageBox.warning(None, "Cảnh báo tương thích Môi trường", warning_msg)

    # 6. Nạp Settings (Theme, etc.) & UI
    splash.show_message("Initializing UI...")
    app.processEvents()
    theme = settings.get("theme", "light")
    logger.info(f"Áp dụng theme: {theme}")
    
    window = MainWindow(recovery_mgr)
    window.setWindowTitle(f"OCR PDF Pro v{APP_VERSION}")
    
    splash.show_message("Ready.")
    app.processEvents()
    
    window.showMaximized()
    splash.finish(window) # Đóng Splash khi cửa sổ chính hiện lên
    
    # 6. Kiểm tra Recovery Session
    if recovery_mgr.has_recovery_session():
        from PySide6.QtWidgets import QMessageBox
        reply = QMessageBox.question(window, 'Phát hiện phiên làm việc cũ', 
            'Hệ thống phát hiện bạn có một tài liệu chưa được lưu trước khi ứng dụng đóng đột ngột. Bạn có muốn khôi phục không?',
            QMessageBox.Yes | QMessageBox.No, QMessageBox.Yes)
        if reply == QMessageBox.Yes:
            logger.info("Đang tiến hành khôi phục session...")
            state = recovery_mgr.load_recovery_session()
            if state and state.opened_file:
                window.pdf_worker.open_pdf(state.opened_file)
                # Tạm thời chỉ mở lại file, Phase sau sẽ nắn nót khôi phục từng lệnh
        else:
            recovery_mgr.clear_recovery()
            
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
