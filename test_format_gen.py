
from src.docx_generator import auto_convert_to_docx
import os
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH

# Create a sample markdown file with a table
md_content = """# Test Document

## Table Section

Here is a paragraph that should be justified. It needs to be long enough to show the justification effect clearly. So I am writing a few sentences here to ensure that it wraps to the next line and we can see the alignment.

| Name | Age | Role |
|------|-----|------|
| Alice | 30 | Engineer |
| Bob | 25 | Designer |
| Charlie | 35 | Manager |

End of table.
"""

with open("test_format.md", "w") as f:
    f.write(md_content)

# Convert to DOCX
docx_file = auto_convert_to_docx("test_format.md")

if docx_file and os.path.exists(docx_file):
    print(f"SUCCESS: Generated {docx_file}")
    
    # Verify formatting
    doc = Document(docx_file)
    
    # Check Normal style
    style = doc.styles['Normal']
    print(f"Normal Style Font: {style.font.name}")
    print(f"Normal Style Size: {style.font.size.pt if style.font.size else 'None'}")
    
    # Check paragraph alignment
    print("\nParagraph Analysis:")
    for i, p in enumerate(doc.paragraphs):
        if p.text.strip():
            align = p.alignment
            style_name = p.style.name
            print(f"[{i}] Style: {style_name} | Align: {align} | Text: {p.text[:30]}...")
            
else:
    print("FAILURE: Could not generate DOCX")
