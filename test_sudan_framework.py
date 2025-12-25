#!/usr/bin/env python3
"""
Test: Generate Sudan Conflict Framework Diagram
"""

from src.ascii_diagram_generator import ASCIIDiagramGenerator

# Initialize generator
gen = ASCIIDiagramGenerator("test_output/sudan_framework")

# Test the Sudan conflict framework
description = """Framework: Sudan Conflict Structure
The Elite Core (Khartoum-based), The Periphery (Darfur/Kordofan/Blue Nile/South), 
Instrumental Violence (RSF vs SAF), Humanitarian Catastrophe"""

print("Generating Sudan Conflict Framework...")
result = gen.generate_from_ascii(description, "sudan_conflict_framework.png")

if result:
    print(f"✅ Generated: {result}")
else:
    print("❌ Generation failed")
