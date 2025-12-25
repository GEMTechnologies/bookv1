
import os
import sys
from src.docx_generator import auto_convert_to_docx

def debug_docx_flow():
    print("🔍 Starting DOCX Debug Flow")
    
    # 1. Create dummy MD file
    md_file = os.path.abspath("debug_test.md")
    with open(md_file, "w") as f:
        f.write("# Debug Test\n\nThis is a test.")
    print(f"✅ Created MD: {md_file}")
    
    # 2. Convert to DOCX
    print("\n🔄 Converting to DOCX...")
    try:
        docx_file = auto_convert_to_docx(md_file)
        print(f"✅ Conversion returned: {docx_file}")
    except Exception as e:
        print(f"❌ Conversion failed: {e}")
        return

    # 3. Verify existence
    if docx_file and os.path.exists(docx_file):
        print(f"✅ File exists on disk: {docx_file}")
        print(f"   Size: {os.path.getsize(docx_file)} bytes")
    else:
        print(f"❌ File NOT found on disk: {docx_file}")
        return

    # 4. Simulate Notifier Check
    print("\n📧 Simulating Notifier Check...")
    expected_docx = md_file.replace('.md', '.docx')
    print(f"   Notifier expects: {expected_docx}")
    
    if os.path.exists(expected_docx):
        print("✅ Notifier would find the file.")
    else:
        print("❌ Notifier would NOT find the file.")
        print(f"   Actual DOCX is at: {docx_file}")
        
    # 5. Cleanup
    # os.remove(md_file)
    # if os.path.exists(docx_file):
    #    os.remove(docx_file)

if __name__ == "__main__":
    debug_docx_flow()
