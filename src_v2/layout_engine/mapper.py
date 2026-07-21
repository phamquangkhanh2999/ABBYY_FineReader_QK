from typing import List
from ..document.logical.models import LogicalPage, LogicalParagraph
from ..document.word.models import Document as WordDocument, Paragraph as WordParagraph, Run as WordRun, Style

class LogicalToWordMapper:
    """
    Translates Logical Document structures into Word structures.
    """
    def map_document(self, logical_pages: List[LogicalPage]) -> WordDocument:
        doc = WordDocument()
        for i, page in enumerate(logical_pages):
            for log_para in page.paragraphs:
                word_para = self._map_paragraph(log_para)
                doc.elements.append(word_para)
            
            # Simple page break between logical pages if not the last one (omitted for now)
        return doc

    def _map_paragraph(self, log_para: LogicalParagraph) -> WordParagraph:
        word_para = WordParagraph(style=Style())
        
        # In a real implementation, we would map the exact physical spans to runs 
        # and extract their fonts and styles.
        # For this stub, we just join all text.
        text = log_para.get_text()
        if text.strip():
            run = WordRun(text=text)
            word_para.runs.append(run)
            
        return word_para
