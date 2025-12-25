#!/usr/bin/env python3
"""
Test PlantUML Integration in Book Formatter
"""

from src.intelligent_book_formatter import IntelligentBookFormatter

# Create formatter
formatter = IntelligentBookFormatter(
    metadata={'title': 'Test Book', 'author': 'Test Author'},
    art_style='academic'
)

# Sample chapter with complex diagram
chapter_content = """
# Sudan Conflict Framework

The political economy of Sudan's conflict can be understood through a structural framework:

[DIAGRAM: Framework showing Sudan conflict structure with THE ELITE CORE connected to THE PERIPHERY 
via exclusion and political marginalization, then to INSTRUMENTAL VIOLENCE through militarization and 
state-sponsored militias, leading to HUMANITARIAN CATASTROPHE through displacement and resource competition, 
with armed resistance and fractured state feedback loops creating cycles]

This framework illustrates how central control creates peripheral resistance.
"""

print("=" * 70)
print("Testing PlantUML Integration in Book Formatter")
print("=" * 70)

formatter.add_chapter_from_markdown(
    number=1,
    title="Sudan Conflict Analysis",  
    markdown_content=chapter_content
)

print("\n✅ Test complete! Check if PlantUML was used.")
print("\nLook for:")
print("  - '✅ PlantUML initialized (FREE complex diagrams)'")
print("  - '✅ PlantUML generated (FREE): ...'")
