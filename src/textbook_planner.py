"""
Textbook Planner - Hierarchical expansion for textbook sections
"""
from typing import List
from src.generator import LLMGenerator



def expand_section_to_topics(generator: LLMGenerator, section_title: str, num_topics: int = 1) -> List[str]:
    """
    Do not expand section into topics. Just return the section title as a single topic.
    """
    return [section_title]


