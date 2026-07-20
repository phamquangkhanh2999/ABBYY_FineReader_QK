from models.pdf_object import PDFObject
from core.command_manager import TransformObjectCommand, MacroCommand
from typing import List
import fitz

class AlignmentManager:
    @staticmethod
    def align_left(doc: fitz.Document, objects: List[PDFObject]) -> MacroCommand:
        if not objects or len(objects) < 2: return None
        min_x = min([obj.bbox[0] for obj in objects])
        
        macro = MacroCommand("Align Left")
        for obj in objects:
            w = obj.bbox[2] - obj.bbox[0]
            new_bbox = (min_x, obj.bbox[1], min_x + w, obj.bbox[3])
            if obj.bbox != new_bbox:
                cmd = TransformObjectCommand(doc, obj, obj.bbox, new_bbox)
                macro.add_command(cmd)
        return macro

    @staticmethod
    def align_center(doc: fitz.Document, objects: List[PDFObject]) -> MacroCommand:
        if not objects or len(objects) < 2: return None
        centers = [(obj.bbox[0] + obj.bbox[2])/2 for obj in objects]
        avg_center = sum(centers) / len(centers)
        
        macro = MacroCommand("Align Center")
        for obj in objects:
            w = obj.bbox[2] - obj.bbox[0]
            new_x0 = avg_center - w/2
            new_bbox = (new_x0, obj.bbox[1], new_x0 + w, obj.bbox[3])
            if obj.bbox != new_bbox:
                cmd = TransformObjectCommand(doc, obj, obj.bbox, new_bbox)
                macro.add_command(cmd)
        return macro

    @staticmethod
    def align_right(doc: fitz.Document, objects: List[PDFObject]) -> MacroCommand:
        if not objects or len(objects) < 2: return None
        max_x = max([obj.bbox[2] for obj in objects])
        
        macro = MacroCommand("Align Right")
        for obj in objects:
            w = obj.bbox[2] - obj.bbox[0]
            new_bbox = (max_x - w, obj.bbox[1], max_x, obj.bbox[3])
            if obj.bbox != new_bbox:
                cmd = TransformObjectCommand(doc, obj, obj.bbox, new_bbox)
                macro.add_command(cmd)
        return macro

    @staticmethod
    def distribute_vertical(doc: fitz.Document, objects: List[PDFObject]) -> MacroCommand:
        if not objects or len(objects) < 3: return None
        
        # Sort objects by Y coordinate
        sorted_objs = sorted(objects, key=lambda o: o.bbox[1])
        min_y = sorted_objs[0].bbox[1]
        max_y = sorted_objs[-1].bbox[3]
        
        total_height_available = max_y - min_y
        total_object_height = sum([o.bbox[3] - o.bbox[1] for o in sorted_objs])
        
        if len(objects) == 1: return None
        gap = (total_height_available - total_object_height) / (len(objects) - 1)
        
        macro = MacroCommand("Distribute Vertical")
        current_y = min_y
        for obj in sorted_objs:
            h = obj.bbox[3] - obj.bbox[1]
            new_bbox = (obj.bbox[0], current_y, obj.bbox[2], current_y + h)
            if obj.bbox != new_bbox:
                cmd = TransformObjectCommand(doc, obj, obj.bbox, new_bbox)
                macro.add_command(cmd)
            current_y += h + gap
            
        return macro
