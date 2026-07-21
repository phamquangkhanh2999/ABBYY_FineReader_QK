from typing import Dict, Any
from ..interfaces import IPipelineStage
from ...project.session import ProjectSession
from ...layout_engine.mapper import LogicalToWordMapper

class LayoutStage(IPipelineStage):
    """
    Translates the Logical Document Model to the final Word Document Model.
    """
    def __init__(self):
        self.mapper = LogicalToWordMapper()
        
    def get_name(self) -> str:
        return "LayoutStage"
        
    def execute(self, session: ProjectSession, config: Dict[str, Any]) -> bool:
        if not session.document_model.logical_pages:
            return False
            
        word_doc = self.mapper.map_document(session.document_model.logical_pages)
        session.document_model.word_document = word_doc
        
        return True
