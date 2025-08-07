# Docling Document Converter

A Python application for converting documents (PDF, DOCX, etc.) to Markdown or JSON format using Docling.

## Setup Instructions

### 1. Prerequisites
- Python 3.8 or higher
- pip package manager

### 2. Create and activate virtual environment
```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate

# On Windows:
# venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

## Usage

### Basic usage
```bash
python docling_example.py <document_path_or_url>
```

### Examples

**Convert an ArXiv paper to Markdown:**
```bash
python docling_example.py https://arxiv.org/pdf/2408.09869
```

**Convert a local PDF to Markdown:**
```bash
python docling_example.py document.pdf
```

**Convert to JSON format:**
```bash
python docling_example.py https://arxiv.org/pdf/2408.09869 --format json
```

**Save output to a file:**
```bash
python docling_example.py https://arxiv.org/pdf/2408.09869 --output paper.md
```

**Convert and save as JSON:**
```bash
python docling_example.py document.pdf --format json --output result.json
```

### Command-line options
- `source`: Path to local file or URL to document (required)
- `--format, -f`: Output format - `markdown` (default) or `json`
- `--output, -o`: Path to save the output file
- `--print, -p`: Print output to console (default if no output file specified)

### Help
```bash
python docling_example.py --help
```

## Supported Document Types
Docling supports various document formats including:
- PDF
- DOCX
- PPTX
- HTML
- Images (with OCR capabilities)
- And more

## Notes
- The first run may take longer as Docling downloads required models
- Internet connection is required for processing URLs
- Large documents may take some time to process