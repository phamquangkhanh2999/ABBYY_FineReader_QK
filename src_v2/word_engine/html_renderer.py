from ..document.word.models import Document as WordDocument, Paragraph as WordParagraph, Table as WordTable
# Assuming there is an Image model, if not we will just not import it or use a dummy.
# Let's check models.py again to be sure if Image exists, but for now we just import the ones we know exist and remove Image.

class HTMLRenderer:
    """
    Renders WordDocument to HTML for displaying in a QTextEdit/WebView.
    """
    def render(self, doc: WordDocument) -> str:
        html = ["<html><body style='font-family: Arial; padding: 20px;'>"]
        for element in doc.elements:
            if isinstance(element, WordParagraph):
                html.append(self._render_paragraph(element))
            elif isinstance(element, WordTable):
                html.append(self._render_table(element))
            # Image is removed for now since it's not defined
        html.append("</body></html>")
        return "".join(html)

    def _render_paragraph(self, para: WordParagraph) -> str:
        # Simplistic rendering
        text_content = "".join([run.text for run in para.runs])
        style = ""
        if para.style:
            style += f"font-family: {para.style.font_name}; "
            style += f"font-size: {para.style.font_size}pt; "
            if para.style.is_bold: style += "font-weight: bold; "
            if para.style.is_italic: style += "font-style: italic; "
        return f"<p style='{style}'>{text_content}</p>"
        
    def _render_table(self, table: WordTable) -> str:
        return "<table border='1'><tr><td>(Table Mock)</td></tr></table>"
