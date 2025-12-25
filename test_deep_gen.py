
import os
from src.docx_generator import auto_convert_to_docx

# Simulate deep directory structure
deep_dir = "output/Test_Chapter/sections"
os.makedirs(deep_dir, exist_ok=True)

md_file = os.path.join(deep_dir, "Section_1_Test.md")

with open(md_file, "w") as f:
    f.write("# Test Section\n\nThis is a test in a deep directory.")

print(f"Created MD: {md_file}")

# Convert
docx_file = auto_convert_to_docx(md_file)

if docx_file and os.path.exists(docx_file):
    print(f"SUCCESS: Generated {docx_file}")
    # Verify it is in the same directory
    if os.path.dirname(docx_file) == deep_dir:
        print("✅ Location correct")
    else:
        print(f"❌ Location incorrect: {docx_file}")
else:
    print("FAILURE: Could not generate DOCX")
