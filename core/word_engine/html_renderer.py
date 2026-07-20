from core.document_engine.document_model import DocumentModel, Paragraph, Run
from utils.logger import logger

class HTMLRenderer:
    """
    Chuyển đổi DocumentModel thành chuỗi HTML để nhúng vào QTextEdit (WordEditorWorkspace)
    """
    
    @staticmethod
    def render(document: DocumentModel) -> str:
        html_parts = []
        html_parts.append('<html><head><style>')
        html_parts.append('body { background-color: #f0f0f0; margin: 0; padding: 20px; }')
        html_parts.append('.page { background-color: white; margin-bottom: 20px; padding: 40px; box-shadow: 0 0 5px rgba(0,0,0,0.1); }')
        html_parts.append('</style></head><body>')
        
        for page in document.pages:
            html_parts.append('<div class="page">')
            for para in page.paragraphs:
                html_parts.append(HTMLRenderer._render_paragraph(para))
            html_parts.append('</div>')
            
        html_parts.append('</body></html>')
        return "".join(html_parts)
        
    @staticmethod
    def _render_paragraph(para: Paragraph) -> str:
        # QTextEdit hỗ trợ text-indent hoặc margin-left đơn giản
        margin_left = int(para.indent) if para.indent > 0 else 0
        html = f'<p style="text-align: {para.alignment}; margin-left: {margin_left}px; margin-top: 5px; margin-bottom: 5px;">'
        
        for run in para.runs:
            html += HTMLRenderer._render_run(run)
            
        html += '</p>'
        return html
        
    @staticmethod
    def _render_run(run: Run) -> str:
        if not run.text.strip():
            # Khoảng trắng
            return run.text.replace(" ", "&nbsp;")
            
        styles = []
        styles.append(f"font-family: '{run.font_family}'")
        # Chuyển đổi size từ pt. PyMuPDF lấy size là pt (float).
        styles.append(f"font-size: {int(run.font_size)}pt")
        styles.append(f"color: {run.color}")
        
        if run.bold:
            styles.append("font-weight: bold")
        if run.italic:
            styles.append("font-style: italic")
            
        style_str = "; ".join(styles)
        
        # Escape các ký tự HTML cơ bản nếu cần, hoặc dùng trực tiếp (nhưng nên escape < >)
        safe_text = run.text.replace('<', '&lt;').replace('>', '&gt;')
        return f'<span style="{style_str}">{safe_text}</span>'
