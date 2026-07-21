from typing import Dict, Any, List
from dataclasses import dataclass, field
from .physical.models import PhysicalPage
from .logical.models import LogicalPage
from .word.models import WordDocument

@dataclass
class DocumentModel:
    """
    The Single Source of Truth for the entire OCR PDF Pro V2 system.
    Maintains the document state across three layers of abstraction to prevent data loss.
    """
    # Layer 1: Raw Physical Data (from Document Intelligence Providers)
    physical_pages: List[PhysicalPage] = field(default_factory=list)
    
    # Layer 2: Semantically Analyzed Structure (from Analysis Stage)
    logical_pages: List[LogicalPage] = field(default_factory=list)
    
    # Layer 3: MS Word DOM (from Word Engine)
    word_document: WordDocument = field(default_factory=WordDocument)
    
    # Cross-layer metadata (e.g. source file info, conversion profile used)
    metadata: Dict[str, Any] = field(default_factory=dict)
