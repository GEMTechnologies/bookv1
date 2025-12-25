import sys
import os

# Add src to path
sys.path.append(os.getcwd())

from src.generator import LLMGenerator
from src.textbook_planner import expand_section_to_topics, expand_topic_to_subsections, Topic

class SpyGenerator(LLMGenerator):
    def __init__(self):
        self.last_prompt = ""
        
    def generate(self, prompt: str, max_tokens: int = 2000) -> str:
        self.last_prompt = prompt
        print(f"Captured prompt length: {len(prompt)}")
        
        # Return mock data based on what's expected
        if "topics" in prompt:
            return "\n".join([f"{i}. Topic {i}" for i in range(1, 5)]) # Return 4 topics
        elif "subsections" in prompt:
            return "\n".join([f"{i}. Subsection {i}" for i in range(1, 4)]) # Return 3 subsections
        return "Mock response"

def test_config():
    generator = SpyGenerator()
    
    print("Testing expand_section_to_topics...")
    topics = expand_section_to_topics(generator, "Test Section", num_topics=4)
    
    # Verify Prompt Content
    if "South Sudan" not in generator.last_prompt:
        print("❌ FAILED: 'South Sudan' context missing from topic prompt")
    else:
        print("✅ PASSED: 'South Sudan' context found in topic prompt")
        
    # Verify Structure
    if len(topics) != 4:
        print(f"❌ FAILED: Expected 4 topics, got {len(topics)}")
    else:
        print(f"✅ PASSED: Got {len(topics)} topics")

    print("\nTesting expand_topic_to_subsections...")
    topic = Topic("Test Topic")
    subsections = expand_topic_to_subsections(generator, "Test Section", topic, num_subsections=3)
    
    # Verify Prompt Content
    if "South Sudan" not in generator.last_prompt:
        print("❌ FAILED: 'South Sudan' context missing from subsection prompt")
    else:
        print("✅ PASSED: 'South Sudan' context found in subsection prompt")
        
    # Verify Structure
    if len(subsections) != 3:
        print(f"❌ FAILED: Expected 3 subsections, got {len(subsections)}")
    else:
        print(f"✅ PASSED: Got {len(subsections)} subsections")

if __name__ == "__main__":
    test_config()
