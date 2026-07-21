import numpy as np
from typing import Dict, Any
from rapidocr_onnxruntime import RapidOCR
from ..interfaces import IRecognitionProvider
from ...document.physical.models import PhysicalPage, PhysicalSpan, BBox

class RapidOCRProvider(IRecognitionProvider):
    def __init__(self):
        self.engine = RapidOCR()
        
    def get_provider_id(self) -> str:
        return "provider.rapidocr.v1"
        
    def recognize(self, image_source: np.ndarray, config: Dict[str, Any]) -> PhysicalPage:
        # Get dimensions
        height, width = image_source.shape[:2]
        page = PhysicalPage(page_num=config.get("page_num", 1), width=width, height=height)
        
        ocr_result, elapse = self.engine(image_source)
        if ocr_result:
            for item in ocr_result:
                box = item[0]
                text = item[1]
                conf = float(item[2])
                
                xs = [p[0] for p in box]
                ys = [p[1] for p in box]
                
                bbox = BBox(
                    x0=float(min(xs)),
                    y0=float(min(ys)),
                    x1=float(max(xs)),
                    y1=float(max(ys))
                )
                
                # RapidOCR doesn't give us individual glyphs out of the box,
                # so we store the whole recognized string as a physical span.
                span = PhysicalSpan(text=text, bbox=bbox, confidence=conf)
                page.spans.append(span)
                
        return page
