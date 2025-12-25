#!/usr/bin/env python3
"""
Generate 4-Page Sample Book with Varied Diagram Types
"""

from src.intelligent_book_formatter import IntelligentBookFormatter, BookMetadata

metadata = BookMetadata(
    title='Sudan Political Analysis',
    author='ABRAHAM KUOL NYUON & ROBERT MAYOM DENG',
    publisher='Parj Africa Publishers Ltd'
)

formatter = IntelligentBookFormatter(
    metadata=metadata,
    art_style='academic'
)

print("=" * 70)
print("Generating 4-Page Sample Book with Varied Diagrams")
print("=" * 70)

# Page 1: Conflict Framework (Standard Flow with Feedback)
chapter1 = """
# Chapter 1: Conflict Structure

The political economy of Sudan demonstrates a clear hierarchical structure of power and violence.

[DIAGRAM: Framework showing THE ELITE CORE (Khartoum-based) connected to THE PERIPHERY (Darfur, Kordofan, Blue Nile, South) through exclusion, then to INSTRUMENTAL VIOLENCE (RSF vs SAF) through militarization, leading to HUMANITARIAN CATASTROPHE through displacement, with armed resistance and fractured state creating feedback loops]

This structural framework reveals how centralized power creates peripheral resistance, which in turn fragments state authority.
"""

# Page 2: Governance Concepts (Mind Map)
chapter2 = """
# Chapter 2: Governance Principles

Democratic governance requires multiple interconnected concepts working together.

[DIAGRAM: Governance concepts include democracy, accountability, transparency, participation, rule of law, human rights]

Each concept reinforces the others in a functional democratic system.
"""

# Page 3: Peace-Building Tasks (WBS/Tree)
chapter3 = """
# Chapter 3: Peace-Building Framework

Post-conflict reconstruction requires systematic attention to multiple domains.

[DIAGRAM: Peace-building tasks include security provision, governance reform, economic development, social reconciliation, institutional capacity building, justice mechanisms]

These tasks must be pursued simultaneously for sustainable peace.
"""

# Page 4: Economic Challenges (Standard Flow)
chapter4 = """
# Chapter 4: Economic Crisis Cycle

South Sudan's economic challenges demonstrate a self-reinforcing cycle.

[DIAGRAM: Process flow showing oil dependency leading to revenue volatility, causing currency instability, resulting in inflation crisis, leading back to increased oil dependency through state desperation]

Breaking this cycle requires economic diversification and fiscal reform.
"""

# Add all chapters
formatter.add_chapter_from_markdown(1, "Conflict Structure", chapter1)
formatter.add_chapter_from_markdown(2, "Governance Principles", chapter2)
formatter.add_chapter_from_markdown(3, "Peace-Building Framework", chapter3)
formatter.add_chapter_from_markdown(4, "Economic Crisis Cycle", chapter4)

# Generate HTML output
try:
    html_content = formatter.generate_html()
    output_path = "output/sample_4pages_varied_diagrams.html"
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    print(f"\n✅ Generated: {output_path}")
    print("\n📊 This sample includes:")
    print("  1️⃣ Standard Flow with Feedback (Conflict Structure)")
    print("  2️⃣ Mind Map (Governance Concepts) - if available")
    print("  3️⃣ WBS Tree (Peace-Building Tasks)")
    print("  4️⃣ Process Flow (Economic Cycle)")
    print("\n🎨 Each diagram has unique colors based on content!")
    print("=" * 70)
    
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()
