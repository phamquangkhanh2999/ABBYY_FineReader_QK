import os
import sys

# Add project root to sys path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from src_v2.project.session import ProjectSession
from src_v2.pipeline.runner import PipelineRunner
from src_v2.pipeline.stages.import_stage import ImportStage
from src_v2.pipeline.stages.recognition_stage import RecognitionStage
from src_v2.analysis.ordering.reading_order import ReadingOrderSorter
from src_v2.analysis.builders.paragraph_builder import ParagraphBuilder

def run_test():
    print("--- Khởi chạy OCR PDF Pro V5 Pipeline ---")
    
    # 1. Khởi tạo Project Session
    session = ProjectSession("test_project_1", "./work_dir")
    
    # MOCK: Lấy một ảnh mẫu (bạn có thể thay thế bằng file thật)
    sample_img = "C:/Users/qkhanh/Downloads/Tai-Ngoai-22.jpg"
    session.add_source_file(sample_img)
    
    print(f"Đã nạp file nguồn: {sample_img}")
    
    # 2. Xây dựng Pipeline
    runner = PipelineRunner()
    
    # Gắn các Plugin (Stage) vào Pipeline
    runner.add_stage(ImportStage())
    runner.add_stage(RecognitionStage())
    
    # 3. Thực thi Pipeline
    print("Đang chạy Pipeline (Import -> Recognition)...")
    success = runner.execute(session)
    
    if not success:
        print("Pipeline thất bại!")
        return
        
    print("\n--- KẾT QUẢ RECOGNITION (TẦNG PHYSICAL) ---")
    doc_model = session.document_model
    
    for i, page in enumerate(doc_model.physical_pages):
        print(f"Trang {page.page_num} ({page.width}x{page.height}): Tìm thấy {len(page.spans)} Physical Spans")
        
        # 4. Chạy Analysis Stage (thủ công cho test này)
        print("\nĐang chạy Analysis (Reading Order -> Paragraph Builder)...")
        sorter = ReadingOrderSorter()
        builder = ParagraphBuilder()
        
        sorted_spans = sorter.sort(page.spans)
        logical_paras = builder.build(sorted_spans)
        
        print("\n--- KẾT QUẢ ANALYSIS (TẦNG LOGICAL) ---")
        print(f"Đã gộp thành {len(logical_paras)} Logical Paragraphs.")
        
        for p_idx, para in enumerate(logical_paras):
            text = " ".join([span.text for line in para.lines for span in line.spans])
            print(f"  Đoạn {p_idx+1}: {text[:50]}...")
            
    print("\nPipeline Test Hoàn Thành 100%!")

if __name__ == "__main__":
    run_test()
