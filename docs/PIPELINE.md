# Render Pipeline (V2)

The execution flow of OCR PDF Pro V2 follows a strict, unidirectional pipeline:
`Importer` -> `Recognition` -> `Physical Layout` -> `Logical Layout` -> `Semantic Structure` -> `Renderer`

## 1. Import Phase
`src_v2/importer` handles file ingestion.
- `PDFImporter`: Extracts native text (if available) to bypass OCR. Renders pages to images for the Recognition step.
- `ImageImporter`: Loads raw image formats and applies necessary pre-processing (deskew, binarization if needed).

## 2. Recognition Phase
`src_v2/recognition` performs low-level data extraction.
- Calls pluggable engines (`PaddleOCR`, `Tesseract`, etc.).
- **Output:** Raw list of `TextSpan` objects (Text, BBox, Confidence). At this stage, there is zero knowledge of paragraphs or layout.

## 3. Physical Layout Phase
Groups raw spans into geometric constructs.
- **Line Construction:** Merges horizontally adjacent spans into Text Lines.
- **Block Grouping:** Merges vertically adjacent text lines into generic Text Blocks based on line spacing and overlap.
- **Table Detection:** Identifies grid lines or visual features to define Table bounding boxes.
- **Image Detection:** Identifies non-text image regions.

## 4. Logical Layout Phase
Determines the structural flow of the document (Reading Order).
- **Column Detection:** Splits the page into vertical columns to prevent text from jumping across margins.
- **Reading Order:** Sorts the physical blocks chronologically based on human reading patterns (Top-to-Bottom, Left-to-Right within columns).
- **Paragraph Construction:** Identifies paragraph boundaries by analyzing first-line indentations and post-paragraph spacing.

## 5. Semantic Structure Phase
Applies heuristics to classify the logical blocks into meaningful Document Elements.
- Detects `Heading` if a paragraph is short, bold, and larger than body text.
- Detects `Header/Footer` based on absolute Y-coordinates spanning multiple pages.
- Detects `List` by looking for leading bullet characters or numbered sequences.
- Detects `Caption` below images.

## 6. Rendering Phase
`src_v2/export` and `src_v2/ui` take the finalized `DocumentModel` and draw it.
- **Qt Renderer:** Translates `DocumentModel` into `QTextDocument` for visual editing inside the application. Listens to edits and mutates the `DocumentModel` accordingly.
- **DOCX Renderer:** Traverses the `DocumentModel` and maps nodes to the `python-docx` API.
  - **Editable Mode:** Uses native DOCX flow (`add_paragraph`, `add_table`).
  - **Fidelity Mode:** Injects absolute `<w:frame>` or `<w:drawing>` XML for precise coordinate matching.
