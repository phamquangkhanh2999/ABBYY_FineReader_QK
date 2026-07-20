from typing import List, Dict
import time

class RecoveryState:
    def __init__(self):
        self.session_id: str = ""
        self.opened_file: str = ""
        self.current_page: int = 0
        self.unsaved_changes: int = 0
        self.timestamp: float = time.time()
        
    def to_dict(self) -> dict:
        return {
            "session_id": self.session_id,
            "opened_file": self.opened_file,
            "current_page": self.current_page,
            "unsaved_changes": self.unsaved_changes,
            "timestamp": self.timestamp
        }
        
    @staticmethod
    def from_dict(data: dict) -> 'RecoveryState':
        state = RecoveryState()
        state.session_id = data.get("session_id", "")
        state.opened_file = data.get("opened_file", "")
        state.current_page = data.get("current_page", 0)
        state.unsaved_changes = data.get("unsaved_changes", 0)
        state.timestamp = data.get("timestamp", time.time())
        return state
