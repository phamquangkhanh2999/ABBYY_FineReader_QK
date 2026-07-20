from core.command_manager import CommandManager, Command, MacroCommand
from models.change_record import ChangeRecord
from utils.logger import logger
from typing import List

class ChangeTracker:
    def __init__(self, cmd_manager: CommandManager):
        self.cmd_manager = cmd_manager
        self.cmd_manager.add_listener(self.on_command)
        self.records: List[ChangeRecord] = []

    def on_command(self, command: Command, action: str):
        # action is 'execute', 'undo', or 'redo'
        # For simple tracking, we log execution. If undo, we could mark record as undone, 
        # but for now we just append a new record or simple list it.
        
        desc = command.__class__.__name__
        if hasattr(command, 'description'):
            desc = command.description
            
        record = ChangeRecord(
            action=action.upper(),
            object_type="COMMAND",
            description=desc,
            page=0
        )
        self.records.append(record)
        logger.info(f"ChangeTracker: Logged {action} of {desc}")

    def get_history(self) -> List[ChangeRecord]:
        return self.records
        
    def clear(self):
        self.records.clear()
