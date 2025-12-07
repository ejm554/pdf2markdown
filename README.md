# pdf2markdown

A simple, user-friendly command-line tool for converting PDF documents to Markdown with high accuracy. Built on [Marker](https://github.com/datalab-to/marker), it uses machine learning to intelligently preserve document structure, formatting, and layout.

## Why pdf2markdown?

- **High Accuracy:** AI-powered conversion preserves headings, tables, lists, and document structure
- **Easy to Use:** Simple CLI with sensible defaults
- **Handles Complex Documents:** Works well with multi-column layouts, scientific papers, books, and machine-generated PDFs
- **Batch Processing:** Convert single files or entire directories
- **Format Preservation:** Extracts tables (as HTML), equations (as LaTeX), and images

## Installation

> **⚠️ Note:** First run downloads ~4 GB of machine-learning models. Ensure you have adequate disk space and a stable internet connection. This is a one-time download that takes 5-10 minutes.

### Requirements
- **~ 4 GB free disk space** (ML models, one-time download)
- **8 GB+ RAM recommended** (4 GB minimum)
- Stable internet connection (for first-time setup)

### Install

```bash
pip install marker-pdf
```

Download the script:
```bash
# Clone the repository
git clone https://github.com/yourusername/pdf2markdown.git
cd pdf2markdown

# Make executable (Linux/Mac)
chmod +x pdf_to_markdown.py
```

### Optional: OCR Support

For scanned PDFs or images, install Tesseract:

```bash
# Ubuntu/Debian
sudo apt-get install tesseract-ocr

# macOS
brew install tesseract

# Windows
# Download from: https://github.com/UB-Mannheim/tesseract/wiki
```

## Usage

### Basic Usage

Convert a single PDF:
```bash
python pdf_to_markdown.py input.pdf
```

Specify output location:
```bash
python pdf_to_markdown.py input.pdf output.md
```

### Batch Conversion

Convert all PDFs in a directory:
```bash
python pdf_to_markdown.py input_folder/ output_folder/
```

### Examples

```bash
# Convert a book
python pdf_to_markdown.py my-book.pdf

# Convert research papers
python pdf_to_markdown.py papers/ markdown_output/

# Convert with specific output name
python pdf_to_markdown.py report.pdf final-report.md
```

## Features

### What Gets Converted

- ✅ **Headings and hierarchy** - Document structure preserved
- ✅ **Tables** - Converted to HTML tables
- ✅ **Lists** - Bulleted and numbered lists
- ✅ **Code blocks** - Preserved with formatting
- ✅ **Equations** - Converted to LaTeX (where detected)
- ✅ **Images** - Extracted and referenced
- ✅ **Multi-column layouts** - Intelligently handled
- ✅ **Multi-language** - Supports most languages

### What Works Best

- Digital PDFs (not scanned)
- Books and documentation
- Scientific papers and reports
- Machine-generated PDFs
- Documents with clear structure

## Performance

| Environment | Speed |
|-------------|-------|
| CPU only | ~2-10 seconds/page |
| GPU (CUDA) | ~0.5-2 seconds/page |
| First run | +5-10 minutes (model download) |

**Note:** First run requires downloading ~4 GB of models (5-10 minutes). Models are cached at `~/.cache/marker/`. Subsequent conversions are much faster.

## Extending the Tool

### Adding Custom Options

Edit `pdf_to_markdown.py` to expose more Marker options:

```python
# Example: Force OCR on all pages
from marker.convert import convert_single_pdf

markdown_text, images, metadata = convert_single_pdf(
    str(input_path),
    force_ocr=True  # Add custom options
)
```

### Using Marker's Advanced Features

For more control, you can call Marker directly in your Python code:

```python
from marker.convert import convert_single_pdf
from marker.models import load_all_models

# Load models once for batch processing
model_list = load_all_models()

# Convert with custom settings
markdown, images, metadata = convert_single_pdf(
    "input.pdf",
    model_list,
    max_pages=10,           # Limit pages
    languages=["English"],  # Specify languages
    batch_multiplier=2      # Increase batch size
)
```

### Integration with Other Tools

**Combine with Pandoc for further conversion:**
```bash
# PDF → Markdown → DOCX
python pdf_to_markdown.py input.pdf output.md
pandoc output.md -o output.docx
```

**Use in shell scripts:**
```bash
#!/bin/bash
for pdf in *.pdf; do
    python pdf_to_markdown.py "$pdf"
done
```

**Python integration:**
```python
import subprocess

result = subprocess.run(
    ['python', 'pdf_to_markdown.py', 'input.pdf', 'output.md'],
    capture_output=True
)
```

## Troubleshooting

### Common Issues

**"Marker is not installed"**
```bash
pip install marker-pdf
```

**Slow first run**
- Normal - models are being downloaded (~4 GB)
- Subsequent runs will be much faster

**"Out of memory" errors**
- Process fewer pages at a time
- Use `--max_pages` to limit conversion
- Close other applications
- Consider using CPU instead of GPU

**"Download failed" or "Out of disk space"**
- Ensure 5GB+ free disk space
- Check internet connection is stable
- Models download to `~/.cache/marker/` (Linux/Mac) or `%USERPROFILE%\.cache\marker\` (Windows)

**Poor conversion quality**
- Verify PDF isn't corrupted
- For scanned PDFs, install Tesseract OCR
- Try enabling `--force_ocr` option (requires code modification)
- Check if PDF has selectable text

## Resources

### Learn More About Marker

- **Official Repository:** https://github.com/datalab-to/marker
- **Documentation:** See Marker's README for advanced options
- **API Usage:** https://github.com/adithya-s-k/marker-api
- **Benchmarks:** Marker vs other tools comparison in official repo

### Understanding Markdown

- **Markdown Guide:** https://www.markdownguide.org/
- **CommonMark Spec:** https://commonmark.org/
- **GitHub Flavored Markdown:** https://github.github.com/gfm/

### Alternative Tools

If pdf2markdown doesn't meet your needs:

- **pdfplumber** - Fast, Python-based text extraction
- **PyMuPDF (fitz)** - Lightweight PDF parsing
- **nougat** - Specialized for academic papers with equations
- **MinerU** - Alternative AI-based PDF parser
- **Pandoc** - Swiss army knife for document conversion

## Contributing

Contributions welcome! Areas for improvement:

- Add more CLI options (page ranges, OCR settings, etc.)
- Progress bars for large documents
- Configuration file support
- Better error handling and logging
- Tests and CI/CD

## How It Works

1. **Model Loading:** Downloads pre-trained ML models (first run only)
2. **Layout Detection:** AI identifies document structure (headings, tables, columns)
3. **Text Extraction:** Extracts text while preserving reading order
4. **Format Conversion:** Converts to Markdown with proper formatting
5. **Post-Processing:** Cleans up spacing, formatting inconsistencies

## Limitations

- Not all equations convert to LaTeX (requires detection first)
- Complex tables may have minor formatting issues
- Whitespace/indentation not always perfect
- Works best with digital PDFs (limited OCR for scanned docs)
- Very complex layouts may need manual review

## License

This tool is provided as-is for personal and educational use. 

Marker (the underlying library) is licensed under GPL-3.0. See [Marker's license](https://github.com/datalab-to/marker/blob/master/LICENSE) for details.

## Acknowledgments

Built on top of [Marker](https://github.com/datalab-to/marker) by Vik Paruchuri and contributors. All credit for the conversion quality goes to the Marker team.

---

**Questions or issues?** Open an issue on GitHub or check the [Marker documentation](https://github.com/datalab-to/marker).
