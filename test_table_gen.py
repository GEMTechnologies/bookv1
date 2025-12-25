
from src.docx_generator import auto_convert_to_docx
import os

# Create a sample markdown file with a table
md_content = """# Test Document

## Table Section

Here is a table:

| Name | Age | Role |
|------|-----|------|
| Alice | 30 | Engineer |
| Bob | 25 | Designer |
| Charlie | 35 | Manager |

End of table.
"""

with open("test_table.md", "w") as f:
    f.write(md_content)

# Convert to DOCX
docx_file = auto_convert_to_docx("test_table.md")

if docx_file and os.path.exists(docx_file):
    print(f"SUCCESS: Generated {docx_file}")
else:
    print("FAILURE: Could not generate DOCX")
