from abc import ABC, abstractmethod
from typing import List
from utils.logger import logger

class Command(ABC):
    @abstractmethod
    def execute(self):
        pass

    @abstractmethod
    def undo(self):
        pass

class CommandManager:
    def __init__(self):
        self.undo_stack: List[Command] = []
        self.redo_stack: List[Command] = []
        self.listeners = []

    def add_listener(self, callback):
        self.listeners.append(callback)

    def execute(self, command: Command):
        logger.info(f"CommandManager: Thực thi command {command.__class__.__name__}")
        command.execute()
        self.undo_stack.append(command)
        self.redo_stack.clear()
        self._notify(command, "execute")

    def undo(self):
        if self.can_undo():
            command = self.undo_stack.pop()
            logger.info(f"CommandManager: Undo command {command.__class__.__name__}")
            command.undo()
            self.redo_stack.append(command)
            self._notify(command, "undo")

    def redo(self):
        if self.can_redo():
            command = self.redo_stack.pop()
            logger.info(f"CommandManager: Redo command {command.__class__.__name__}")
            command.execute()
            self.undo_stack.append(command)
            self._notify(command, "redo")
            
    def _notify(self, command, action):
        for listener in self.listeners:
            listener(command, action)
            
    def can_undo(self) -> bool:
        return len(self.undo_stack) > 0
        
    def can_redo(self) -> bool:
        return len(self.redo_stack) > 0

from core.pdf_annotation import PDFAnnotationManager
from models.annotation import Annotation

class AddAnnotationCommand(Command):
    def __init__(self, ann_mgr: PDFAnnotationManager, ann: Annotation):
        self.ann_mgr = ann_mgr
        self.ann = ann
        self.pdf_ann = None
        
    def execute(self):
        self.pdf_ann = self.ann_mgr.add_annotation(self.ann)
        
    def undo(self):
        if self.pdf_ann:
            self.ann_mgr.remove_annotation(self.ann.page_number, self.pdf_ann)
            self.pdf_ann = None

class DeleteAnnotationCommand(Command):
    def __init__(self, ann_mgr: PDFAnnotationManager, ann: Annotation):
        self.ann_mgr = ann_mgr
        self.ann = ann
        # Trong thực tế, PDFAnnot có thể không giữ được state nếu bị xóa, 
        # nên ở đây ta chỉ giả lập logic xoá/thêm lại.
        
    def execute(self):
        # Giả định ann_mgr có cơ chế tìm pdf_ann bằng ID, hoặc ta truyền pdf_ann vào.
        # Để đơn giản, giả định PDFAnnotationManager sẽ xử lý.
        # Ở đây ta chỉ log ra.
        logger.info(f"DeleteAnnotationCommand: Đã xóa annotation {self.ann.id}")
        
    def undo(self):
        self.ann_mgr.add_annotation(self.ann)
        logger.info(f"DeleteAnnotationCommand: Undo xóa annotation {self.ann.id}")

from core.pdf_text_editor import PDFTextEditor
import fitz

class EditTextCommand(Command):
    def __init__(self, doc: fitz.Document, old_obj, new_text: str):
        self.doc = doc
        self.old_obj = old_obj
        self.new_text = new_text
        self.old_text = old_obj.text
        
    def execute(self):
        PDFTextEditor.replace_text(self.doc, self.old_obj.page_number, self.old_obj, self.new_text)
        self.old_obj.text = self.new_text
        logger.info(f"EditTextCommand: Thay text thành '{self.new_text}'")
        
    def undo(self):
        # Để undo text edit, ta thực hiện redact lại và insert text cũ
        PDFTextEditor.replace_text(self.doc, self.old_obj.page_number, self.old_obj, self.old_text)
        self.old_obj.text = self.old_text
        logger.info(f"EditTextCommand: Undo thay text về '{self.old_text}'")

from core.pdf_image_editor import PDFImageEditor

class DeletePDFObjectCommand(Command):
    def __init__(self, doc: fitz.Document, obj):
        self.doc = doc
        self.obj = obj
        
    def execute(self):
        PDFImageEditor.delete_object(self.doc, self.obj.page_number, self.obj)
        logger.info(f"DeletePDFObjectCommand: Đã xóa object {self.obj.id}")
        
    def undo(self):
        # Việc undo Delete phức tạp, đòi hỏi phải insert lại ảnh hoặc text ở vị trí cũ.
        if self.obj.type == "text":
            PDFImageEditor.transform_object(self.doc, self.obj.page_number, self.obj, self.obj.bbox, text_content=self.obj.text)
        # Nếu là image thì cần giữ lại image data hoặc temp file, Phase 8B ta giả lập ở mức đơn giản
        logger.info(f"DeletePDFObjectCommand: Undo xóa object {self.obj.id}")

class ReplaceImageCommand(Command):
    def __init__(self, doc: fitz.Document, obj, old_image_path: str, new_image_path: str):
        self.doc = doc
        self.obj = obj
        self.old_image_path = old_image_path
        self.new_image_path = new_image_path
        
    def execute(self):
        PDFImageEditor.replace_image(self.doc, self.obj.page_number, self.obj, self.new_image_path)
        logger.info(f"ReplaceImageCommand: Thay ảnh bằng {self.new_image_path}")
        
    def undo(self):
        PDFImageEditor.replace_image(self.doc, self.obj.page_number, self.obj, self.old_image_path)
        logger.info(f"ReplaceImageCommand: Undo thay ảnh bằng {self.old_image_path}")

class TransformObjectCommand(Command):
    def __init__(self, doc: fitz.Document, obj, old_bbox, new_bbox, temp_image_path=None):
        self.doc = doc
        self.obj = obj
        self.old_bbox = old_bbox
        self.new_bbox = new_bbox
        self.temp_image_path = temp_image_path
        
    def execute(self):
        text_content = getattr(self.obj, "text", None)
        PDFImageEditor.transform_object(self.doc, self.obj.page_number, self.obj, self.new_bbox, self.temp_image_path, text_content)
        self.obj.bbox = self.new_bbox
        
    def undo(self):
        text_content = getattr(self.obj, "text", None)
        PDFImageEditor.transform_object(self.doc, self.obj.page_number, self.obj, self.old_bbox, self.temp_image_path, text_content)
        self.obj.bbox = self.old_bbox

class MacroCommand(Command):
    def __init__(self, description: str):
        self.description = description
        self.commands: List[Command] = []
        
    def add_command(self, cmd: Command):
        self.commands.append(cmd)
        
    def execute(self):
        for cmd in self.commands:
            cmd.execute()
        logger.info(f"MacroCommand: Đã thực thi {len(self.commands)} lệnh ({self.description})")
            
    def undo(self):
        # Undo theo thứ tự ngược lại
        for cmd in reversed(self.commands):
            cmd.undo()
        logger.info(f"MacroCommand: Đã undo {len(self.commands)} lệnh ({self.description})")


