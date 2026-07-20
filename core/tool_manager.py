from utils.logger import logger
from tools.base_tool import BaseTool

class ToolManager:
    def __init__(self):
        self.current_tool: BaseTool = None
        self.tools = {}

    def register_tool(self, name: str, tool: BaseTool):
        self.tools[name] = tool
        
    def set_tool(self, name: str):
        if name not in self.tools:
            logger.error(f"Tool {name} không tồn tại!")
            return
            
        if self.current_tool:
            self.current_tool.deactivate()
            
        self.current_tool = self.tools[name]
        self.current_tool.activate()
        logger.info(f"Đã kích hoạt tool: {name}")

    def handle_mouse_press(self, event):
        if self.current_tool:
            self.current_tool.mouse_press(event)

    def handle_mouse_move(self, event):
        if self.current_tool:
            self.current_tool.mouse_move(event)

    def handle_mouse_release(self, event):
        if self.current_tool:
            self.current_tool.mouse_release(event)
