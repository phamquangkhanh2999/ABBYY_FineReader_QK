# Document Model Definition (V2)

The `DocumentModel` is the central source of truth for the entire application. It represents a deeply hierarchical and semantic view of a document. It is agnostic to the input source (PDF or Image) and the output destination (Qt or DOCX).

## 1. Hierarchy

```text
Document
 ├── Metadata (Title, Author, Creation Date)
 ├── Settings (Page Size, Orientation, Margins)
 ├── Styles (Global paragraph and character styles)
 └── Pages
      └── Sections (Multi-column definitions)
           ├── Headers / Footers
           ├── Paragraphs
           │    └── Runs (Text fragments with unified styling)
           ├── Tables
           │    └── Rows
           │         └── Cells
           │              └── Paragraphs
           ├── Images (Inline or Floating)
           ├── Figures (Images with captions)
           ├── Lists (Bullet, Numbered)
           └── Shapes / DrawingObjects
```

## 2. Core Entities

### Document
The root node. Holds global references, styles, and a collection of `Page` objects.

### Page
Represents a physical page. Contains dimensions and the reading-order sorted list of elements (Sections, Paragraphs).

### Section
A logical grouping within a page that dictates layout rules, such as column counts (e.g., a 2-column layout area).

### BlockElement (Base Class)
Any block-level element like Paragraph, Table, or Figure. All block elements share common attributes:
- `bbox`: Absolute bounding box `(x, y, w, h)`.
- `alignment`: Left, Center, Right, Justify.
- `spacing`: Before, After, Line Spacing.

### Paragraph
A standard block of text. Composed of one or more `Run` objects.
- `semantic_type`: Enum (Normal, Heading 1-6, Caption, Footnote).
- `indentation`: Left, Right, First Line.

### Run
The smallest text unit. Represents a continuous string of text that shares the exact same formatting.
- `text`: String content.
- `font_name`: e.g., "Arial".
- `font_size`: Float.
- `is_bold`, `is_italic`, `is_underline`.
- `color`: RGB tuple.

### Table
A grid structure containing `Row` objects, which in turn contain `Cell` objects.
- `borders`: Definition of grid lines.
- `col_widths`: List of column widths.

### Cell
A container identical in capability to a `Section`, allowing nested `Paragraphs` or even nested `Tables`.
- `row_span`, `col_span`.
- `background_color`.
