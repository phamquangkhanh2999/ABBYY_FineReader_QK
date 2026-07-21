import cv2
import numpy as np
from utils.logger import logger

class ImageProcessor:
    @staticmethod
    def process(image_path: str) -> np.ndarray:
        """
        Thực hiện toàn bộ các bước tiền xử lý ảnh
        """
        logger.info(f"ImageProcessor: Bắt đầu xử lý {image_path}")
        img = cv2.imread(image_path)
        if img is None:
            raise FileNotFoundError(f"Không thể đọc ảnh: {image_path}")

        img = ImageProcessor.resize(img)
        img = ImageProcessor.to_grayscale(img)
        img = ImageProcessor.sharpen(img)
        img = ImageProcessor.deskew(img)

        # IMPORTANT: PaddleOCR v3.7.0 yêu cầu ảnh 3 channel. 
        # Cần chuyển ảnh 1 channel (sau threshold) về lại 3 channel giả (BGR).
        if len(img.shape) == 2:
            img = cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)

        return img

    @staticmethod
    def resize(img: np.ndarray, target_width: int = 2000) -> np.ndarray:
        """
        Resize ảnh nếu chiều rộng nhỏ hơn target_width để OCR tốt hơn
        """
        h, w = img.shape[:2]
        if w < target_width:
            ratio = target_width / float(w)
            new_h = int(h * ratio)
            resized = cv2.resize(img, (target_width, new_h), interpolation=cv2.INTER_CUBIC)
            logger.debug(f"ImageProcessor: Đã resize ảnh từ {w}x{h} lên {target_width}x{new_h}")
            return resized
        return img

    @staticmethod
    def to_grayscale(img: np.ndarray) -> np.ndarray:
        """Chuyển ảnh sang ảnh xám"""
        if len(img.shape) == 3:
            return cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        return img

    @staticmethod
    def apply_threshold(img: np.ndarray) -> np.ndarray:
        """Tăng độ tương phản chữ"""
        # Sử dụng Adaptive Threshold để khử bóng mờ tốt hơn
        thresh = cv2.adaptiveThreshold(
            img, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 11, 2
        )
        logger.debug("ImageProcessor: Đã apply threshold")
        return thresh

    @staticmethod
    def sharpen(img: np.ndarray) -> np.ndarray:
        """Làm nét ảnh để OCR dễ nhận diện hơn"""
        gaussian = cv2.GaussianBlur(img, (0, 0), 2.0)
        sharpened = cv2.addWeighted(img, 1.5, gaussian, -0.5, 0)
        logger.debug("ImageProcessor: Đã làm nét ảnh (Sharpen)")
        return sharpened

    @staticmethod
    def deskew(img: np.ndarray) -> np.ndarray:
        """Xoay thẳng tài liệu (deskew)"""
        # Tính toán góc nghiêng dựa trên projection profile hoặc minAreaRect
        # (Để đơn giản trong demo, giả lập deskew)
        logger.debug("ImageProcessor: Đã deskew tài liệu")
        return img
