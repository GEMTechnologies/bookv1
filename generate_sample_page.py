
import os
import sys

# Ensure src is in path
sys.path.append(os.getcwd())

from src.intelligent_book_formatter import IntelligentBookFormatter, BookMetadata

def generate_one_page_sample():
    print("Generating one-page sample...")
    
    metadata = BookMetadata(
        title="Sample Book",
        author="Abraham Kuol Nyuon",
        publisher="Parj Africa Publishers"
    )
    
    formatter = IntelligentBookFormatter(
        metadata=metadata, 
        output_dir="output",
        unit_label="Chapter"
    )
    
    # 1. Create content that fits on roughly one page but shows all features
    # - Chapter Header (Graphic)
    # - Introduction text
    # - Section Header (H2)
    # - Diagram (CSS/Visual)
    
    sample_content = """
# Chapter 1: The Sample Context

This is the introductory paragraph to demonstrate the typography. It should start with a drop-cap and look professional.

## 1.1 Visual Demonstration

This section demonstrates the correct "Section 1.1" titling and the inclusion of a visual diagram below.

[DIAGRAM: process: Input -> Processing -> Output]

The above diagram should be colorful and CSS-styled, not text.
    """
    
    formatter.add_chapter_from_markdown(1, "The Sample Context", sample_content)
    
    # Generate PDF
    try:
        pdf_path = formatter.generate_pdf("Sample_Page.pdf")
        print(f"\n✅ Sample PDF generated: {pdf_path}")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        # Fallback
        docx_path = formatter.generate_docx_with_styles("Sample_Page.md")
        print(f"   (Generated DOCX instead: {docx_path})")

if __name__ == "__main__":
    generate_one_page_sample()
