#!/usr/bin/env python3
"""
Docling Document Converter Example
A Python program demonstrating document conversion using Docling.
"""

import sys
import time
import argparse
from pathlib import Path
from typing import Optional
from docling.document_converter import DocumentConverter


def convert_document(
    source: str,
    output_format: str = "markdown",
    output_file: Optional[str] = None
) -> tuple[str, dict]:
    """
    Convert a document using Docling.
    
    Args:
        source: Path to local file or URL to document
        output_format: Output format ('markdown' or 'json')
        output_file: Optional path to save the output
        
    Returns:
        Tuple of (converted content, timing statistics)
    """
    try:
        timing_stats = {}
        start_time = time.time()
        timing_stats['start_time'] = time.strftime('%H:%M:%S')
        
        print(f"Converting document: {source}")
        print(f"Output format: {output_format}")
        print("Processing document...")
        
        # Create converter instance
        init_start = time.time()
        converter = DocumentConverter()
        timing_stats['initialization'] = time.time() - init_start
        
        # Convert the document (includes downloading if URL)
        processing_start = time.time()
        is_url = source.startswith(('http://', 'https://'))
        if is_url:
            print("Downloading and processing document...")
        else:
            print("Reading and processing document...")
        
        result = converter.convert(source)
        processing_end = time.time()
        timing_stats['processing'] = processing_end - processing_start
        
        if is_url:
            # Estimate download vs processing time (approximate)
            timing_stats['download_estimate'] = timing_stats['processing'] * 0.3
            timing_stats['parse_estimate'] = timing_stats['processing'] * 0.7
        
        # Export to desired format
        export_start = time.time()
        if output_format.lower() == "markdown":
            output = result.document.export_to_markdown()
        elif output_format.lower() == "json":
            output = result.document.export_to_json()
        else:
            raise ValueError(f"Unsupported output format: {output_format}")
        timing_stats['export'] = time.time() - export_start
        
        # Save to file if specified
        if output_file:
            save_start = time.time()
            output_path = Path(output_file)
            output_path.write_text(output)
            timing_stats['save'] = time.time() - save_start
            timing_stats['output_file'] = output_file
        
        timing_stats['total'] = time.time() - start_time
        timing_stats['source'] = source
        timing_stats['format'] = output_format
        timing_stats['is_url'] = is_url
        
        return output, timing_stats
        
    except Exception as e:
        print(f"Error converting document: {e}", file=sys.stderr)
        raise


def main():
    """Main function to handle command-line arguments and run conversion."""
    parser = argparse.ArgumentParser(
        description="Convert documents using Docling",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Convert a local PDF to Markdown
  python docling_example.py document.pdf
  
  # Convert a URL to JSON
  python docling_example.py https://example.com/doc.pdf --format json
  
  # Save output to file
  python docling_example.py document.docx --output output.md
        """
    )
    
    parser.add_argument(
        "source",
        help="Path to local file or URL to document"
    )
    
    parser.add_argument(
        "--format",
        "-f",
        choices=["markdown", "json"],
        default="markdown",
        help="Output format (default: markdown)"
    )
    
    parser.add_argument(
        "--output",
        "-o",
        help="Path to save the output file"
    )
    
    parser.add_argument(
        "--print",
        "-p",
        action="store_true",
        help="Print output to console (default if no output file specified)"
    )
    
    args = parser.parse_args()
    
    try:
        # Perform conversion
        result, timing_stats = convert_document(
            source=args.source,
            output_format=args.format,
            output_file=args.output
        )
        
        # Print to console if requested or no output file specified
        if args.print or not args.output:
            print("\n" + "="*50)
            print("CONVERTED DOCUMENT:")
            print("="*50)
            print(result)
        
        # Print timing summary at the end
        print("\n" + "="*50)
        print("PROCESSING SUMMARY:")
        print("="*50)
        print(f"Source: {timing_stats['source']}")
        print(f"Output format: {timing_stats['format']}")
        print(f"Started at: {timing_stats['start_time']}")
        print("\nTiming breakdown:")
        print(f"  • Initialization: {timing_stats['initialization']:.2f} seconds")
        
        if timing_stats['is_url']:
            print(f"  • Download + Processing: {timing_stats['processing']:.2f} seconds")
            if 'download_estimate' in timing_stats:
                print(f"    - Download (estimate): ~{timing_stats['download_estimate']:.2f} seconds")
                print(f"    - Parsing (estimate): ~{timing_stats['parse_estimate']:.2f} seconds")
        else:
            print(f"  • Document processing: {timing_stats['processing']:.2f} seconds")
        
        print(f"  • Export to {timing_stats['format']}: {timing_stats['export']:.2f} seconds")
        
        if 'save' in timing_stats:
            print(f"  • Save to file: {timing_stats['save']:.2f} seconds")
            print(f"    Output saved to: {timing_stats['output_file']}")
        
        print(f"\nTotal time: {timing_stats['total']:.2f} seconds")
        print("\nConversion completed successfully!")
        
    except Exception as e:
        print(f"Conversion failed: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()