# Bản Đặc Tả Kiến Trúc Tuyệt Đối (ABBYY-Tier Architecture)

Mục tiêu của tài liệu này là xác lập một kiến trúc không chỉ là "tốt" mà là **Hoàn Hảo (Tiệm cận/Vượt ABBYY FineReader)**. Khung sườn này được thiết kế để xử lý tài liệu đa định dạng, đa ngôn ngữ, với độ phức tạp cực cao.

## User Review Required

> [!CAUTION]
> Đây là bản thiết kế hội tụ toàn bộ 15 điểm tối quan trọng của bạn, bao gồm việc tách bạch Physical/Logical Layer, thêm Word Engine, Font Engine, và Job System.
> 
> Vui lòng kiểm tra lần cuối. Nếu bạn duyệt, tôi sẽ lưu thành `docs/ARCHITECTURE_FINAL.md` và chúng ta chính thức đóng băng kiến trúc để bắt đầu viết code!

---

## 1. Cấu Trúc Cây Thư Mục Tuyệt Đối (`src_v2`)

```text
src_v2/
├── app/                  # Application core, DI Container
├── project/              # Project persistence, session, storage, cache
├── pipeline/             # Plugin-based Pipeline điều phối tuần tự các Stage
├── importer/             # File loaders (pdf, image, clipboard, scanner, office, dragdrop)
├── preprocessing/        # Deskew, denoise, enhance, binarize
├── recognition/          
│   ├── providers/        # rapidocr, windows, paddle, azure, google, openai
│   ├── registry.py       
│   ├── selector.py       
│   └── interfaces.py     # Trả về RecognitionResult (Glyph, Polygon, Confidence, Writing Direction)
├── analysis/             # Các detector độc lập
│   ├── reading_order/
│   ├── paragraph/
│   ├── style/
│   ├── table/
│   ├── list/
│   ├── semantic/
│   ├── quality/          # Đánh giá Text/Layout/Table Score (98%, 96%, 92%)
│   └── builders/
├── layout_engine/        # Trái tim bóc tách bố cục (Paragraph, table, column, spacing, floating)
├── document/             # Document Model (3 Tầng Dữ Liệu)
│   ├── physical/         # bbox, rotation, font, baseline, glyph, image, confidence
│   ├── logical/          # paragraph, table, header, caption, column, list
│   ├── word/             # Section, Paragraph, Run, Style, Footnote, Bookmark, TOC
│   ├── serializers/
│   └── validators/
├── word_engine/          # Chuyển đổi Logical sang Word (layout_builder, style_builder...)
├── renderer/             # Abstract rendering
│   ├── visual/           # Qt, HTML, SVG (Không làm thay đổi DocumentModel)
│   └── export/           # DOCX, PDF, Markdown, JSON
├── workspace/            # Môi trường tương tác
│   ├── commands/         # Command Pattern (Undo/Redo mạnh mẽ)
│   ├── selection/
│   ├── history/
│   └── editor.py         # UI gửi Command, Single Source of Truth
├── export/               # Quản lý Export theo định dạng
│   ├── docx/
│   ├── pdf/
│   ├── html/
│   └── markdown/
├── jobs/                 # Job System (Import Job -> Recognition Job -> Analysis Job) hỗ trợ Batch
├── profiles/             # Conversion Profiles (Fast, Balanced, Scanned Book, Invoice, Mixed...)
├── services/             # Core Services dùng chung
│   ├── font/             # FontResolver, FontMapper, FontMetrics (Chống nhảy font)
│   ├── language/
│   ├── spellcheck/
│   └── resources/
├── diagnostics/          # logging, profiler, telemetry, crash_report
└── ui/                   # Giao diện người dùng
```

## 2. Document Model (3 Tầng Phân Lớp)
Cấu trúc Document được chia làm 3 lớp dữ liệu tuần tự, lưu trữ toàn bộ trạng thái tài liệu:
1. **Physical Layer**: Dữ liệu thô từ Provider (BBox, Glyph, Baseline, Rotation).
2. **Logical Layer**: Cấu trúc ngữ nghĩa được Analysis bóc tách (Table, Paragraph, List).
3. **Word Layer**: Cấu trúc DOM hoàn hảo giống Microsoft Word (Section, Run, Bookmark, Hyperlink).

## 3. Hệ Thống Rendering và Export
- **Visual Renderer**: Dùng để hiển thị lên Workspace (Qt, HTML). Workspace tương tác bằng `Command`, tuyệt đối không lưu dữ liệu trực tiếp trên `QTextDocument`.
- **Export Renderer**: Chuyển DocumentModel thành tệp. Hỗ trợ 3 chế độ cốt lõi:
  1. `Maximum Editing`: Ưu tiên Flow Layout.
  2. `Maximum Layout`: Ưu tiên Absolute Positioning.
  3. `Clean Word`: Giữ bố cục 90% nhưng cực sạch (Không TextBox).

## 4. Job System & Pipeline bằng Plugin
Toàn bộ quá trình chạy qua hàng đợi `Job Queue` (Phục vụ Batch Processing). Mỗi bước trong Pipeline (Deskew -> OCR -> Paragraph -> Quality -> Render) hoạt động theo mô hình Plugin, giúp việc cắm thêm AI Model sau này không ảnh hưởng đến code cũ.

---

## Open Questions

Kiến trúc này đã hoàn toàn chạm ngưỡng **ABBYY-Tier** như mong muốn của bạn. Bạn đã sẵn sàng để chúng ta "Đóng Băng (Freeze)" bản thiết kế này chưa?
