import inspect
from src.textbook_planner import expand_section_to_topics, expand_topic_to_subsections

def verify_defaults():
    # Check expand_section_to_topics defaults
    sig_topics = inspect.signature(expand_section_to_topics)
    num_topics_default = sig_topics.parameters['num_topics'].default
    print(f"expand_section_to_topics default num_topics: {num_topics_default}")
    
    if num_topics_default != 6:
        print("FAIL: Expected num_topics to be 6")
    else:
        print("PASS: num_topics is 6")

    # Check expand_topic_to_subsections defaults
    sig_subsections = inspect.signature(expand_topic_to_subsections)
    num_subsections_default = sig_subsections.parameters['num_subsections'].default
    print(f"expand_topic_to_subsections default num_subsections: {num_subsections_default}")
    
    if num_subsections_default != 3:
        print("FAIL: Expected num_subsections to be 3")
    else:
        print("PASS: num_subsections is 3")

if __name__ == "__main__":
    verify_defaults()
