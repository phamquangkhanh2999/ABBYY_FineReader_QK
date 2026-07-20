class CoordinateConverter:
    @staticmethod
    def qt_to_pdf(qt_rect: tuple, page_width_pt: float, page_height_pt: float, scale_factor: float) -> tuple:
        """
        Chuyển đổi toạ độ từ QGraphicsScene (Qt) sang PDF (PyMuPDF).
        qt_rect: (x, y, width, height) từ Qt (màn hình)
        scale_factor: Hệ số zoom hiện tại của PDF Viewer
        """
        # PyMuPDF sử dụng (x0, y0, x1, y1) tính từ góc trên bên trái (Top-Left) cho hệ toạ độ chuẩn (nếu không đổi matrix)
        x_qt, y_qt, w_qt, h_qt = qt_rect
        
        x0 = x_qt / scale_factor
        y0 = y_qt / scale_factor
        x1 = (x_qt + w_qt) / scale_factor
        y1 = (y_qt + h_qt) / scale_factor
        
        # Đảm bảo toạ độ không vượt quá giới hạn trang
        x0 = max(0, min(x0, page_width_pt))
        y0 = max(0, min(y0, page_height_pt))
        x1 = max(0, min(x1, page_width_pt))
        y1 = max(0, min(y1, page_height_pt))
        
        return (x0, y0, x1, y1)

    @staticmethod
    def pdf_to_qt(pdf_rect: tuple, scale_factor: float) -> tuple:
        """
        Chuyển đổi (x0, y0, x1, y1) từ PDF sang (x, y, width, height) của QGraphicsScene
        """
        x0, y0, x1, y1 = pdf_rect
        x = x0 * scale_factor
        y = y0 * scale_factor
        w = (x1 - x0) * scale_factor
        h = (y1 - y0) * scale_factor
        
        return (x, y, w, h)

    @staticmethod
    def scene_to_pdf(x_qt: float, y_qt: float, doc, page_num: int, scale_factor: float) -> tuple:
        """
        Chuyển đổi 1 điểm từ Qt Scene sang PDF coordinate.
        """
        pdf_x = x_qt / scale_factor
        pdf_y = y_qt / scale_factor
        
        try:
            page = doc[page_num]
            pdf_x = max(0, min(pdf_x, page.rect.width))
            pdf_y = max(0, min(pdf_y, page.rect.height))
        except Exception:
            pass
            
        return pdf_x, pdf_y
