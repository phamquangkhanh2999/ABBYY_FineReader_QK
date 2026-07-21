from typing import Dict, Any
from ..interfaces import IPipelineStage
from ...project.session import ProjectSession
from ...recognition.providers.rapidocr_provider import RapidOCRProvider

class RecognitionStage(IPipelineStage):
    """
    Executes the Recognition Provider on the loaded images and populates 
    the DocumentModel's physical_pages.
    """
    def __init__(self):
        # In a real DI system, we would inject the provider here via Registry/Selector
        self.provider = RapidOCRProvider()
        
    def get_name(self) -> str:
        return "Recognition Stage"

    def execute(self, session: ProjectSession, config: Dict[str, Any]) -> bool:
        if not hasattr(session, "loaded_images") or not session.loaded_images:
            return False
            
        session.document_model.physical_pages = []
        
        for i, img in enumerate(session.loaded_images):
            # Pass image to the provider
            provider_config = {"page_num": i + 1}
            physical_page = self.provider.recognize(img, provider_config)
            
            # Save raw results to the model
            session.document_model.physical_pages.append(physical_page)
            
        return len(session.document_model.physical_pages) > 0
