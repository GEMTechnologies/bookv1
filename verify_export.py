import os
import sys
from src.export_manager import auto_export_all

def test_export():
    print("Testing Export Logic...")
    
    # Create dummy output dir
    os.makedirs("test_output", exist_ok=True)
    
    # Create dummy sections
    with open("test_output/Section_1_Test.md", "w") as f:
        f.write("# Chapter 1\nContent 1")
        
    with open("test_output/Section_2_Test.md", "w") as f:
        f.write("# Chapter 2\nContent 2")
        
    # Run export
    auto_export_all("test_output")
    
    # Verify
    if os.path.exists("test_output/Complete_Textbook.md"):
        print("✅ Complete_Textbook.md created")
        with open("test_output/Complete_Textbook.md", "r") as f:
            content = f.read()
            if "Content 1" in content and "Content 2" in content:
                print("✅ Content combined correctly")
            else:
                print("❌ Content missing in combined file")
    else:
        print("❌ Complete_Textbook.md NOT created")

    if os.path.exists("test_output/Complete_Textbook.docx"):
        print("✅ Complete_Textbook.docx created")
    else:
        print("❌ Complete_Textbook.docx NOT created")

if __name__ == "__main__":
    test_export()
