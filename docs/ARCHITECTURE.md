# Architecture of Document Understanding Platform (V2)

## 1. Vision & Core Philosophy

The overarching goal of OCR PDF Pro V2 is to transition from a traditional "PDF Editor" into a **Document Understanding Platform**. It treats all incoming sources (PDF, Images, Scans) as raw data and attempts to reverse-engineer the original document's semantic and physical structure.

**Key Tenet:** The `DocumentModel` is the absolute source of truth. The application does not edit PDFs directly. Instead, it extracts data into the `DocumentModel`, allows the user to edit the model via Renderers, and then exports the model to the desired output format (like DOCX).

## 2. High-Level Data Pipeline

The data flows strictly in one direction during extraction:

```mermaid
graph TD
    A[Importer] --> B[Recognition Engine]
    B --> C[Document Analysis]
    C --> D[Document Model]
    D --> E[Renderers]
    E --> F[Word Workspace UI]
    E --> G[DOCX Export]
```

## 3. Core Modules

### 3.1 Importer Layer (`src_v2/importer`)
Responsible for loading various file formats and converting them into a unified intermediate representation (usually Images or raw PDF streams) to be fed into the Recognition Engine.
- Supports PDF, PNG, JPG, TIFF, etc.
- Standardizes DPI and orientation before recognition.

### 3.2 Recognition Engine (`src_v2/recognition`)
Replaces the narrow concept of "OCR". It extracts raw spans, bounding boxes, confidences, and basic styles.
- Extracts native text from PDFs (bypassing OCR when possible).
- Performs OCR on images/scans.
- Pluggable interface (`IRecognitionEngine`) for engines like PaddleOCR, RapidOCR, Tesseract, Azure OCR.

### 3.3 Document Analysis / Layout Engine (`src_v2/layout`)
The AI brain of the system. It takes raw text blocks and reconstructs the document's logical and physical layout.
- **Physical Analysis:** Column detection, line grouping, table bounding box detection.
- **Logical Analysis:** Paragraph building, reading order sorting, table cell mapping.
- **Semantic Analysis:** Identifying Headings, Footers, Captions, Lists based on context and font heuristics.

### 3.4 Document Model (`src_v2/document`)
A rich, hierarchical DOM (Document Object Model) akin to Microsoft Word's internal structure. It completely decouples data from presentation.

### 3.5 Renderers (`src_v2/export` & `src_v2/ui`)
Translates the `DocumentModel` into specific targets.
- **Qt Renderer:** Renders the model onto a `QTextDocument` for interactive editing in the Word Workspace.
- **DOCX Renderer:** Exports the model to a `.docx` file using `python-docx`. Implements two core modes:
  - `Editable Mode`: Favors native Word flow, making editing seamless at the cost of minor layout shifts.
  - `Layout Fidelity Mode`: Favors absolute positioning (frames/textboxes) to maintain pixel-perfect layout replication.
