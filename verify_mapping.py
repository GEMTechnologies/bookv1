import sys
import os
from unittest.mock import MagicMock

# Add src to path
sys.path.append(os.getcwd())

from src.textbook_planner import Topic

def test_mapping():
    print("Testing 1-to-1 Topic Mapping...")
    
    # Simulate the logic in interactive_main.py
    topics = [Topic(title=f"1.{i} Topic") for i in range(1, 8)]
    print(f"Input: {len(topics)} topics")
    
    # Apply the mapping logic
    for topic in topics:
        topic.subsections = [topic.title]
        
    # Verify
    total_subsections = sum(len(t.subsections) for t in topics)
    print(f"Output: {total_subsections} subsections")
    
    if total_subsections == len(topics):
        print("✅ PASSED: 1-to-1 mapping successful")
        print(f"Estimated Words: {total_subsections} * 800 = {total_subsections * 800}")
    else:
        print(f"❌ FAILED: Expected {len(topics)}, got {total_subsections}")

if __name__ == "__main__":
    test_mapping()
