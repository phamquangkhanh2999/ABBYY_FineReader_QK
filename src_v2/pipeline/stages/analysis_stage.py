from typing import Dict, Any, List
from ..interfaces import IPipelineStage
from ...project.session import ProjectSession
from ...document.logical.models import LogicalPage, LogicalParagraph
from ...document.physical.models import PhysicalSpan

class AnalysisStage(IPipelineStage):
    """
    Groups PhysicalSpans (bboxes) into Logical structures like Paragraphs.
    """
    def get_name(self) -> str:
        return "AnalysisStage"
        
    def execute(self, session: ProjectSession, config: Dict[str, Any]) -> bool:
        if not hasattr(session, 'document_model') or not session.document_model.physical_pages:
            return False
            
        session.document_model.logical_pages = []
        
        for phys_page in session.document_model.physical_pages:
            log_page = LogicalPage(page_number=phys_page.page_number)
            
            # Simple heuristic: Group all spans into a single paragraph for now
            # In a real engine, this would analyze Y-coordinates and spacing to form blocks
            if phys_page.spans:
                para = LogicalParagraph()
                para.spans = phys_page.spans
                log_page.paragraphs.append(para)
                
            session.document_model.logical_pages.append(log_page)
            
        return True
