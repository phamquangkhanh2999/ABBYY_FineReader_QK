from typing import List, Dict, Any
from .interfaces import IPipelineStage
from ..project.session import ProjectSession

class PipelineRunner:
    """
    Executes a series of IPipelineStage plugins sequentially.
    """
    def __init__(self):
        self.stages: List[IPipelineStage] = []
        
    def add_stage(self, stage: IPipelineStage):
        self.stages.append(stage)
        
    def execute(self, session: ProjectSession) -> bool:
        """
        Runs the registered pipeline stages on the given ProjectSession.
        """
        for stage in self.stages:
            # print(f"Running pipeline stage: {stage.get_name()}")
            success = stage.execute(session, session.settings)
            if not success:
                print(f"Pipeline failed at stage: {stage.get_name()}")
                return False
                
        return True
