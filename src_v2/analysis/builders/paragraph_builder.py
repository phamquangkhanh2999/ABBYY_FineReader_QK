from typing import List
from ...document.physical.models import PhysicalSpan, BBox
from ...document.logical.models import LogicalParagraph, LogicalLine

class ParagraphBuilder:
    """
    Groups sorted PhysicalSpans into LogicalParagraphs.
    """
    def build(self, sorted_spans: List[PhysicalSpan]) -> List[LogicalParagraph]:
        if not sorted_spans: return []
        
        paragraphs = []
        current_spans = []
        
        # Super naive stub for grouping lines
        last_span = sorted_spans[0]
        
        for span in sorted_spans:
            gap = span.bbox.y0 - last_span.bbox.y1
            if current_spans and gap > 20: # threshold
                paragraphs.append(self._make_para(current_spans))
                current_spans = []
                
            current_spans.append(span)
            last_span = span
            
        if current_spans:
            paragraphs.append(self._make_para(current_spans))
            
        return paragraphs
        
    def _make_para(self, spans: List[PhysicalSpan]) -> LogicalParagraph:
        # Calculate encompassing bbox
        x0 = min(s.bbox.x0 for s in spans)
        y0 = min(s.bbox.y0 for s in spans)
        x1 = max(s.bbox.x1 for s in spans)
        y1 = max(s.bbox.y1 for s in spans)
        
        line = LogicalLine(bbox=BBox(x0, y0, x1, y1), spans=spans)
        return LogicalParagraph(bbox=line.bbox, lines=[line])
