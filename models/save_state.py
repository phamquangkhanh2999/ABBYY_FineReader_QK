from enum import Enum

class SaveState(Enum):
    CLEAN = "CLEAN"
    DIRTY = "DIRTY"
    SAVING = "SAVING"
