"""
Syllabus Parser - Reads the input syllabus and extracts sections
"""
from typing import List, Dict
import re

def parse_syllabus(filepath: str) -> List[Dict[str, str]]:
    """
    Parse syllabus.md and extract chapter and section information.
    
    Supports two formats:
    1. Markdown: # Chapter\n## 1. Section
    2. Plain text: Chapter Title\n    1. Section
    
    Returns:
        List of dicts with 'chapter', 'section_number', 'section_title'
    """
    sections = []
    current_chapter = ""
    
    with open(filepath, 'r', encoding='utf-8') as f:
        for line in f:
            original_line = line
            line = line.strip()
            
            # Skip empty lines
            if not line:
                continue
            
            # Format 1: Markdown headers
            if line.startswith('# '):
                current_chapter = line[2:].strip()
            elif line.startswith('## '):
                section_text = line[3:].strip()
                parts = section_text.split('.', 1)
                if len(parts) == 2:
                    section_number = parts[0].strip()
                    section_title = parts[1].strip()
                    sections.append({
                        'chapter': current_chapter,
                        'section_number': section_number,
                        'section_title': section_title,
                        'topics': []
                    })
            
            # Format 2: Plain text (indented or numbered)
            elif not line.startswith('#'):
                # Debug print
                # print(f"Processing line: '{line}'")
                
                # Check if it's a subsection (starts with number like 1.1)
                # Allow optional dot after number (matches "1.1 Title" and "1.1. Title")
                # Also allow no space after the dot (matches "1.Title" as well as "1. Title")
                match = re.match(r'^\s*(\d+(?:\.\d+)?)\.?\s*(.+)', line)
                if match:
                    topic_title = match.group(2).strip()
                    # Remove trailing notes
                    topic_title = re.sub(r'\s*\([^)]*we should.*\)\.?$', '', topic_title, flags=re.IGNORECASE)
                    
                    # print(f"  -> Found topic: {topic_title}")
                    
                    # Add to the last section's topics
                    if sections:
                        sections[-1].setdefault('topics', []).append(topic_title)
                    else:
                        print(f"Warning: Found topic '{topic_title}' but no section exists yet.")

                # Check if it's a chapter
                elif line.lower().startswith('chapter'):
                    current_chapter = re.sub(r'^chapter\s+\d+:\s*', '', line, flags=re.IGNORECASE)
                    # Start a new section for this chapter
                    match = re.search(r'Chapter\s+(\d+)', line, re.IGNORECASE)
                    section_number = match.group(1) if match else "0"
                    
                    sections.append({
                        'chapter': current_chapter,
                        'section_number': section_number,
                        'section_title': current_chapter,
                        'topics': []
                    })
                
                # Fallback: Check if it's a chapter (no leading spaces/numbers)
                elif not original_line.startswith(' ') and not original_line.startswith('\t'):
                     current_chapter = line
    
    return sections
