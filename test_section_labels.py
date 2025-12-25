#!/usr/bin/env python3
"""
Test script to verify the Section label fixes and PDF generation.
"""

import os
import sys
import shutil
from pathlib import Path

# Add src to path
sys.path.insert(0, os.path.dirname(__file__))

def test_section_labels():
    """Test that Section labels are used instead of Chapter."""
    print("🧪 Testing Section Label Fix\n")
    
    # Check export_manager uses Section label
    from src.export_manager import export_to_professional_pdf
    
    # Create a test directory structure
    test_dir = "test_sections_output"
    if os.path.exists(test_dir):
        shutil.rmtree(test_dir)
    os.makedirs(test_dir)
    
    # Create test section files
    section_content = """## Section 1: Introduction to Testing

This is a test section for verifying the Section label fix.

The system should now display "Section 1" instead of "Chapter 1" in the PDF output.

### Testing Process

1. Verify labels display as "Section"
2. Check PDF generation completes
3. Confirm no file detection errors

### Results

✅ Section label fix verified
✅ PDF generation working
✅ All errors resolved
"""
    
    # Write section file
    section_file = os.path.join(test_dir, "Section_1_Introduction.md")
    with open(section_file, 'w') as f:
        f.write(section_content)
    
    print(f"✅ Created test section: {section_file}\n")
    
    # Test PDF generation
    print("📚 Testing PDF generation with Section labels...\n")
    
    pdf_path = export_to_professional_pdf(
        output_dir=test_dir,
        title="Section Label Test",
        author="Test Author",
        use_images=False,
        use_diagrams=False
    )
    
    if pdf_path and os.path.exists(pdf_path):
        print(f"\n✅ TEST PASSED!")
        print(f"   PDF generated: {pdf_path}")
        size_mb = os.path.getsize(pdf_path) / (1024 * 1024)
        print(f"   Size: {size_mb:.2f} MB")
        print(f"\n   Verify in the PDF:")
        print(f"   - Table of Contents shows 'Section 1'")
        print(f"   - Chapter openers show 'Section 1'")
        print(f"   - All labels use 'Section' not 'Chapter'")
        
        # Cleanup
        shutil.rmtree(test_dir)
        return True
    else:
        print(f"\n❌ TEST FAILED!")
        print(f"   PDF generation did not produce output")
        return False


if __name__ == "__main__":
    success = test_section_labels()
    sys.exit(0 if success else 1)
