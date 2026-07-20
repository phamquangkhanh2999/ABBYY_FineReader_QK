from difflib import SequenceMatcher
from models.compare_result import CompareResult, DiffBlock
from models.normalized_document import NormalizedDocument
from utils.logger import logger
import re

class TextDiff:
    @staticmethod
    def compare(doc1: NormalizedDocument, doc2: NormalizedDocument) -> CompareResult:
        logger.info("TextDiff: Thực hiện so sánh cấp độ từ (word-level)")
        result = CompareResult()
        result.original_doc_id = doc1.id
        result.modified_doc_id = doc2.id
        
        # Tokenize by words for word-level comparison
        text1 = doc1.get_full_text()
        text2 = doc2.get_full_text()
        
        words1 = re.split(r'(\s+)', text1)
        words2 = re.split(r'(\s+)', text2)
        
        matcher = SequenceMatcher(None, words1, words2)
        
        for tag, i1, i2, j1, j2 in matcher.get_opcodes():
            old_chunk = "".join(words1[i1:i2])
            new_chunk = "".join(words2[j1:j2])
            
            # Skip empty whitespace matches to reduce noise
            if tag == 'equal' and not old_chunk.strip():
                continue
                
            if tag == 'replace':
                status = 'modified'
            elif tag == 'delete':
                status = 'removed'
            elif tag == 'insert':
                status = 'added'
            else:
                status = 'unchanged'
                
            if old_chunk or new_chunk:
                result.add_block(DiffBlock(old_text=old_chunk, new_text=new_chunk, status=status))
                
        return result
