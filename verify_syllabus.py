import sys
import os

# Add src to path
sys.path.append(os.getcwd())

from src.syllabus_parser import parse_syllabus

def test_syllabus_parsing():
    print("Testing syllabus parsing...")
    sections = parse_syllabus("syllabus.md")
    
    if not sections:
        print("❌ FAILED: No sections parsed")
        return
        
    print(f"✅ Parsed {len(sections)} chapters")
    
    # Check Chapter 1
    chap1 = sections[0]
    print(f"\nChapter 1 Title: {chap1['chapter']}")
    print(f"Chapter 1 Topics Found: {len(chap1.get('topics', []))}")
    
    expected_topics = 7
    if len(chap1.get('topics', [])) == expected_topics:
        print(f"✅ PASSED: Found {expected_topics} topics for Chapter 1")
    else:
        print(f"❌ FAILED: Expected {expected_topics} topics, found {len(chap1.get('topics', []))}")
        print("Topics found:", chap1.get('topics', []))

    # Check Chapter 2
    chap2 = sections[1]
    print(f"\nChapter 2 Title: {chap2['chapter']}")
    print(f"Chapter 2 Topics Found: {len(chap2.get('topics', []))}")
    
    if len(chap2.get('topics', [])) == 7:
        print("✅ PASSED: Found 7 topics for Chapter 2")
    else:
        print(f"❌ FAILED: Expected 7 topics, found {len(chap2.get('topics', []))}")

if __name__ == "__main__":
    test_syllabus_parsing()
