#!/usr/bin/env python3
"""
Simple PDF to Markdown converter using Marker.

History:
- Created on 2025-12-07 by EJM (author) with assistance of Claude AI.

Usage:
    python pdf_to_markdown.py input.pdf [output.md]
    python pdf_to_markdown.py input_dir/ output_dir/

Features:
- Converts single PDF or entire directory
- Uses Marker for high-quality conversion
- Preserves document structure (headings, tables, etc.)
- Handles machine-generated PDFs well
"""

import argparse
import sys
from pathlib import Path

def check_marker_installed():
    """Check if marker is installed."""
    try:
        import marker
        return True
    except ImportError:
        print("Error: Marker is not installed.")
        print("\nInstall with:")
        print("  pip install marker-pdf")
        print("\nNote: First run will download ~4GB of models")
        return False

def check_and_confirm_models():
    """Check if models exist, and if not, ask user to confirm download."""
    from pathlib import Path
    import os
    
    # Check common cache locations
    cache_dir = Path.home() / '.cache' / 'marker'
    
    # Check if models already exist
    if cache_dir.exists() and any(cache_dir.iterdir()):
        return True
    
    # Models don't exist - warn user
    print("\n" + "="*60)
    print("FIRST RUN NOTICE")
    print("="*60)
    print("Marker needs to download ~4GB of ML models.")
    print("This is a one-time download that will take 5-10 minutes.")
    print(f"Models will be cached at: {cache_dir}")
    print("\nNOTE: Models remain on disk after use.")
    print("To delete later and free up space, run:")
    print(f"  rm -rf {cache_dir}")
    print("="*60)
    
    response = input("\nProceed with download? (yes/no): ").strip().lower()
    
    if response in ['yes', 'y']:
        return True
    else:
        print("Download cancelled. Exiting.")
        return False

def convert_single_pdf(input_path, output_path=None):
    """Convert a single PDF to Markdown."""
    from marker.convert import convert_single_pdf
    from marker.models import load_all_models
    
    input_path = Path(input_path)
    
    if not input_path.exists():
        print(f"Error: File not found: {input_path}")
        return False
    
    # Determine output path
    if output_path is None:
        output_path = input_path.with_suffix('.md')
    else:
        output_path = Path(output_path)
    
    print(f"Converting: {input_path}")
    print(f"Output to: {output_path}")
    
    # Load models (cached after first run)
    print("Loading models (this may take a while on first run)...")

    # Check for model download (before loading models)
    if not check_and_confirm_models():
        return False
    
    # Convert PDF
    try:
        markdown_text, images, metadata = convert_single_pdf(str(input_path))
        
        # Write output
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(markdown_text, encoding='utf-8')
        
        print(f"✓ Conversion complete!")
        print(f"  Pages: {metadata.get('pages', 'unknown')}")
        print(f"  Output: {output_path}")
        
        return True
        
    except Exception as e:
        print(f"✗ Conversion failed: {e}")
        return False

def convert_directory(input_dir, output_dir):
    """Convert all PDFs in a directory."""
    input_dir = Path(input_dir)
    output_dir = Path(output_dir)
    
    if not input_dir.exists():
        print(f"Error: Directory not found: {input_dir}")
        return False
    
    # Find all PDFs
    pdf_files = list(input_dir.glob("*.pdf"))
    
    if not pdf_files:
        print(f"No PDF files found in: {input_dir}")
        return False
    
    print(f"Found {len(pdf_files)} PDF files")
    output_dir.mkdir(parents=True, exist_ok=True)
    
    success_count = 0
    for pdf_file in pdf_files:
        output_file = output_dir / pdf_file.with_suffix('.md').name
        if convert_single_pdf(pdf_file, output_file):
            success_count += 1
        print()  # Blank line between files
    
    print(f"Converted {success_count}/{len(pdf_files)} files successfully")
    return success_count > 0

def main():
    parser = argparse.ArgumentParser(
        description="Convert PDF files to Markdown using Marker",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Convert single file
  python pdf_to_markdown.py document.pdf
  python pdf_to_markdown.py document.pdf output.md
  
  # Convert directory
  python pdf_to_markdown.py pdfs/ markdown/
        """
    )
    
    parser.add_argument(
        'input',
        help='Input PDF file or directory'
    )
    
    parser.add_argument(
        'output',
        nargs='?',
        help='Output Markdown file or directory (optional)'
    )
    
    parser.add_argument(
        '--force',
        action='store_true',
        help='Overwrite existing output files'
    )
    
    args = parser.parse_args()
    
    # Check if marker is installed
    if not check_marker_installed():
        sys.exit(1)
    
    input_path = Path(args.input)
    
    # Determine if input is file or directory
    if input_path.is_file():
        success = convert_single_pdf(args.input, args.output)
    elif input_path.is_dir():
        if args.output is None:
            print("Error: Output directory required when input is a directory")
            sys.exit(1)
        success = convert_directory(args.input, args.output)
    else:
        print(f"Error: Input path does not exist: {input_path}")
        sys.exit(1)

    # Offer to clean up models
    if success:
        print("\n" + "="*60)
        response = input("Delete cached models to free 4GB disk space? (yes/no): ").strip().lower()
        
        if response in ['yes', 'y']:
            from pathlib import Path
            import shutil
            
            cache_dir = Path.home() / '.cache' / 'marker'
            if cache_dir.exists():
                try:
                    shutil.rmtree(cache_dir)
                    print(f"✓ Deleted models at {cache_dir}")
                    print("  (They will re-download if you run the script again)")
                except Exception as e:
                    print(f"✗ Could not delete models: {e}")
        else:
            print("Models retained for future conversions.")
    
    sys.exit(0 if success else 1)

if __name__ == '__main__':
    main()
