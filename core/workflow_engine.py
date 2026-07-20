from typing import List
from core.workflow_step import WorkflowStep
from models.document_session import DocumentSession
from utils.logger import logger

class WorkflowEngine:
    def __init__(self, steps: List[WorkflowStep]):
        self.steps = steps

    def run(self, session: DocumentSession, progress_callback) -> bool:
        total_steps = len(self.steps)
        if total_steps == 0:
            return True
            
        for i, step in enumerate(self.steps):
            logger.info(f"WorkflowEngine: Bắt đầu bước '{step.name}' ({i+1}/{total_steps})")
            
            # Wrap progress callback to reflect overall workflow progress
            def step_progress(msg: str, step_pct: int):
                # Calculate overall percentage
                base_pct = (i / total_steps) * 100
                step_contribution = (step_pct / 100.0) * (100 / total_steps)
                overall_pct = int(base_pct + step_contribution)
                progress_callback(f"[{step.name}] {msg}", overall_pct)
            
            success = step.execute(session, step_progress)
            
            if not success:
                logger.error(f"WorkflowEngine: Lỗi tại bước '{step.name}'")
                return False
                
        logger.info("WorkflowEngine: Hoàn tất tất cả các bước.")
        progress_callback("Hoàn tất quy trình!", 100)
        return True
