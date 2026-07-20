# OCR PDF Pro

OCR PDF Pro là ứng dụng xử lý tài liệu PDF tích hợp trí tuệ nhân tạo giúp nhận diện văn bản tiếng Việt cực chuẩn xác.

## Yêu Cầu Môi Trường
Ứng dụng sử dụng kiến trúc Plugin linh hoạt, tự động lựa chọn Engine AI phù hợp với môi trường.
- Hỗ trợ tốt nhất trên: **Python 3.11, 3.12, 3.14+**
- Mặc định: Ứng dụng sẽ sử dụng **EasyOCR** (được tích hợp sẵn) hoạt động trơn tru trên Python 3.14.

---

## 🚀 Hướng Dẫn Cài Đặt Dành Cho Lập Trình Viên

### 1. Tạo môi trường ảo (Virtual Environment)
Mở Terminal tại thư mục gốc của dự án:
```powershell
py -3.14 -m venv .venv
```

### 2. Kích hoạt môi trường ảo
```powershell
# Trên PowerShell / CMD:
.\.venv\Scripts\activate

# Hoặc trên Git Bash (MINGW64):
source .venv/Scripts/activate
```

### 3. Cài đặt thư viện
```powershell
pip install -r requirements.txt
```

*(Ghi chú: Ứng dụng sẽ dùng EasyOCR. Nếu bạn có Python 3.12 và muốn chạy thêm PaddleOCR, có thể chạy lệnh `pip install paddlepaddle paddleocr` thủ công. Nếu không có, ứng dụng vẫn chạy mượt mà bằng EasyOCR).*

### 4. Chạy ứng dụng (Run Dev)
```powershell
python main.py
```

---

## 📦 Hướng Dẫn Đóng Gói (Build release .exe)

Khi bạn muốn đóng gói thành 1 file `.exe` duy nhất để gửi cho khách hàng (khách hàng không cần cài Python), hãy làm theo các bước sau trong lúc `.venv` **đang được kích hoạt**:

### 1. Cài đặt công cụ Build
```powershell
pip install pyinstaller
```

### 2. Chạy lệnh Build
```powershell
pyinstaller --noconfirm --onedir --windowed --name "OCR PDF Pro" main.py
```

### 3. Kết quả
Thư mục `dist/OCR PDF Pro` sẽ được tạo ra. Bên trong chứa file `OCR PDF Pro.exe` đã được nhúng sẵn lõi AI. Bạn có thể chép thư mục này sang bất kỳ máy tính Windows nào khác để chạy.
