import docx
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from PySide6.QtGui import QTextDocument, QTextBlock
from PySide6.QtCore import Qt
from utils.logger import logger
import traceback

class DocxExporter:
    """
    Xuất nội dung từ QTextDocument ra file Word (.docx)
    Giữ nguyên các định dạng Font, Size, Bold, Italic, Color, Alignment
    """
    @staticmethod
    def export(document: QTextDocument, output_path: str) -> bool:
        try:
            doc = docx.Document()
            
            # Xóa đoạn văn bản rỗng mặc định của python-docx
            if len(doc.paragraphs) > 0:
                p = doc.paragraphs[0]
                p._element.getparent().remove(p._element)
                
            block = document.begin()
            while block.isValid():
                p = doc.add_paragraph()
                
                # Căn lề
                align = block.blockFormat().alignment()
                if align & Qt.AlignLeft:
                    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                elif align & Qt.AlignCenter:
                    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                elif align & Qt.AlignRight:
                    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
                elif align & Qt.AlignJustify:
                    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                    
                # Duyệt qua các phân mảnh (Fragments) có cùng định dạng trong block
                it = block.begin()
                while not it.atEnd():
                    fragment = it.fragment()
                    if fragment.isValid():
                        text = fragment.text()
                        char_format = fragment.charFormat()
                        font = char_format.font()
                        
                        run = p.add_run(text)
                        
                        # Font Name
                        run.font.name = font.family()
                        
                        # Font Size (QTextEdit sometimes uses px or pt, try to get pt)
                        size = font.pointSize()
                        if size > 0:
                            run.font.size = Pt(size)
                            
                        # Styles
                        run.bold = font.bold()
                        run.italic = font.italic()
                        
                        # Color
                        color = char_format.foreground().color()
                        if color.isValid() and color.name() != "#000000": # Nếu khác màu đen mặc định
                            run.font.color.rgb = RGBColor(color.red(), color.green(), color.blue())
                            
                    it += 1
                    
                block = block.next()
                
            doc.save(output_path)
            return True
        except Exception as e:
            logger.error(f"Lỗi khi xuất DOCX: {e}\n{traceback.format_exc()}")
            return False
