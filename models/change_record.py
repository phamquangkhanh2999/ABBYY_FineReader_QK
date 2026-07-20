import uuid
import time
from typing import Optional

class ChangeRecord:
    def __init__(self, action: str, object_type: str, description: str, page: int, before_state: str = "", after_state: str = ""):
        self.id = str(uuid.uuid4())
        self.timestamp = time.time()
        self.action = action # e.g. TEXT_EDIT, IMAGE_REPLACE, TRANSFORM, DELETE, ANNOTATE
        self.object_type = object_type # e.g. TEXT, IMAGE, HIGHLIGHT
        self.description = description
        self.page = page
        self.before_state = before_state
        self.after_state = after_state
        self.user = "local_user"
