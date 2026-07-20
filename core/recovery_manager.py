import os
import json
from config.settings import settings
from models.recovery_state import RecoveryState
from utils.logger import logger

class RecoveryManager:
    def __init__(self):
        self.workspace = settings.get("workspace_path")
        self.recovery_file = os.path.join(self.workspace, "last_session.json")
        if not os.path.exists(self.workspace):
            os.makedirs(self.workspace)
            
        self.current_state = RecoveryState()
        
    def update_state(self, session_id: str, opened_file: str, current_page: int, unsaved_changes: int):
        self.current_state.session_id = session_id
        self.current_state.opened_file = opened_file
        self.current_state.current_page = current_page
        self.current_state.unsaved_changes = unsaved_changes
        self.save_state()

    def save_state(self):
        import time
        self.current_state.timestamp = time.time()
        try:
            with open(self.recovery_file, "w", encoding="utf-8") as f:
                json.dump(self.current_state.to_dict(), f, indent=4)
        except Exception as e:
            logger.error(f"RecoveryManager: Lỗi khi lưu session - {e}")
            
    def has_recovery_session(self) -> bool:
        if os.path.exists(self.recovery_file):
            try:
                with open(self.recovery_file, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    # Nếu có file đang mở và có thay đổi chưa lưu
                    if data.get("opened_file") and data.get("unsaved_changes", 0) > 0:
                        return True
            except:
                pass
        return False
        
    def load_recovery_session(self) -> RecoveryState:
        if os.path.exists(self.recovery_file):
            try:
                with open(self.recovery_file, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    return RecoveryState.from_dict(data)
            except Exception as e:
                logger.error(f"RecoveryManager: Lỗi đọc file recovery - {e}")
        return None
        
    def clear_recovery(self):
        if os.path.exists(self.recovery_file):
            try:
                os.remove(self.recovery_file)
            except:
                pass
