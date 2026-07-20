class EditorSession:
    def __init__(self):
        self.current_object = None
        self.original_text = ""
        self.edited_text = ""
        self.is_editing = False
        
    def start_edit(self, obj):
        self.current_object = obj
        self.original_text = obj.text
        self.edited_text = obj.text
        self.is_editing = True
        
    def end_edit(self):
        self.current_object = None
        self.original_text = ""
        self.edited_text = ""
        self.is_editing = False
