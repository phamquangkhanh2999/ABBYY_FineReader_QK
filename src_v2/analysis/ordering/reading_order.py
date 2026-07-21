from typing import List
from ...document.physical.models import PhysicalSpan

class ReadingOrderSorter:
    """
    Sorts physical spans into top-to-bottom, left-to-right reading order.
    """
    def sort(self, spans: List[PhysicalSpan]) -> List[PhysicalSpan]:
        if not spans: return []
        
        # Extremely basic stub
        # Real logic requires column detection first
        return sorted(spans, key=lambda s: (round(s.bbox.y0 / 10) * 10, s.bbox.x0))
