import os
import json
import time
import fitz
from models.document_session import DocumentSession
from models.annotation import Annotation, AnnotationType
from utils.logger import logger

class PDFSaveService:
    @staticmethod
    def save_pdf(doc: fitz.Document, working_path: str):
        """Lưu đè file PDF đang làm việc"""
        try:
            doc.save(working_path, incremental=False, garbage=3, deflate=True)
            logger.info(f"Đã lưu PDF vào: {working_path}")
            return True
        except Exception as e:
            logger.error(f"Lỗi lưu PDF: {e}")
            return False

    @staticmethod
    def export_pdf(doc: fitz.Document, export_path: str):
        """Xuất PDF thành phẩm ra ngoài"""
        return PDFSaveService.save_pdf(doc, export_path)

    @staticmethod
    def save_annotations_json(annotations: list, json_path: str):
        """Lưu danh sách Annotation ra file JSON để phục hồi"""
        try:
            data = {
                "version": 1,
                "created_at": time.time(),
                "annotations": []
            }
            for ann in annotations:
                data["annotations"].append({
                    "id": ann.id,
                    "type": ann.type.name,
                    "page": ann.page_number,
                    "rect": ann.rect,
                    "color": ann.color,
                    "opacity": ann.opacity,
                    "content": ann.content,
                    "author": ann.author,
                    "created_at": ann.created_at
                })
                
            with open(json_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            logger.info(f"Đã lưu annotations JSON: {json_path}")
            return True
        except Exception as e:
            logger.error(f"Lỗi lưu annotation JSON: {e}")
            return False
