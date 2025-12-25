#!/usr/bin/env python3
"""
Section-Level Design Intelligence Demo
Shows how the system analyzes and assigns designs to different chapter sections
"""

import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.intelligent_book_formatter import IntelligentBookFormatter, BookMetadata, ChapterContent
from src.section_design_intelligence import section_analyzer, multi_design_formatter


def demo_section_analysis():
    """Demonstrate section-level design analysis."""
    
    print("=" * 90)
    print("🧠 SECTION-LEVEL DESIGN INTELLIGENCE DEMO")
    print("=" * 90)
    
    # Sample chapter with mixed content types
    chapter_content = """
# Chapter: Advanced Applications in Technology and Strategy

## Introduction to Business Context

In today's dynamic marketplace, organizations must carefully manage strategic initiatives 
while maintaining operational excellence. Our business strategy emphasizes corporate governance, 
market expansion, and enterprise-wide digital transformation initiatives. Strategic planning 
requires careful analysis of organizational capabilities and competitive positioning.

## Technical Architecture Overview

The system architecture employs microservices patterns with containerized deployment. 
Technical implementation includes API gateways, load balancing, and distributed database 
systems. Programming frameworks leverage asynchronous processing and event-driven architecture. 
Code quality standards enforce unit testing, integration testing, and continuous deployment.

### Advanced Algorithm Design

Consider the following algorithmic approach to optimization problems:

Algorithm complexity analysis reveals O(n log n) performance characteristics. 
The implementation utilizes recursive data structures and dynamic programming techniques. 
Code examples demonstrate efficient memory management and computational efficiency.

## Creative Vision and Innovation

Imagine a world where technology enables unlimited possibilities. Our innovative approach 
combines imaginative thinking with practical engineering. The creative vision drives unique 
solutions that transform how people interact with technology. Storytelling through data 
visualization creates engaging narratives that inspire stakeholders and teams.

## Research Methodology and Analysis

This research employs rigorous scientific methodology with peer-reviewed validation. 
Scholarly investigation examines quantitative metrics and qualitative observations. 
Academic standards ensure reproducibility and transparent documentation of findings. 
Analysis integrates statistical significance testing and systematic literature review.

## Conclusion and Recommendations

In conclusion, the integration of business strategy, technical excellence, creative innovation, 
and scholarly rigor creates comprehensive solutions. Recommendations include continued investment 
in research initiatives and strategic technology adoption.
"""
    
    # Analyze chapter
    print("\n📊 Analyzing Chapter Sections...")
    print("-" * 90)
    
    analysis = multi_design_formatter.process_chapter(
        chapter_content=chapter_content,
        chapter_title="Advanced Applications in Technology and Strategy"
    )
    
    # Print analysis summary
    summary = multi_design_formatter.generate_design_summary(analysis)
    print(summary)
    
    # Detailed section breakdown
    print("\n📋 DETAILED SECTION BREAKDOWN:")
    print("-" * 90)
    
    for idx, design_info in enumerate(analysis['section_designs'], 1):
        print(f"\n{idx}. Section: {design_info['section_title']}")
        print(f"   {'─' * 85}")
        
        template = design_info['template']
        if template:
            colors = template.color_scheme
            
            print(f"   Selected Design:        {template.name}")
            print(f"   Style Type:            {template.style_type}")
            print(f"   Content Type:          {design_info['content_type']}")
            print(f"   Primary Color:         {colors.get('primary', 'N/A')}")
            print(f"   Accent Color:          {colors.get('accent', 'N/A')}")
            print(f"   Reasoning:             {design_info['reasoning']}")
            print(f"   Formal Tone:           {'Yes' if design_info['is_formal'] else 'No'}")
            print(f"   Creative Content:      {'Yes' if design_info['is_creative'] else 'No'}")
            
            # Visual preview
            print(f"\n   🎨 Visual Preview (simulated):")
            print(f"   ┌─────────────────────────────────────────┐")
            print(f"   │ {colors.get('primary', '#000')} {design_info['section_title']:<35} │")
            print(f"   ├─────────────────────────────────────────┤")
            print(f"   │ Content would be styled with:            │")
            print(f"   │ • Header color: {colors.get('primary', 'N/A'):<19} │")
            print(f"   │ • Accent color: {colors.get('accent', 'N/A'):<19} │")
            print(f"   │ • Typography: {template.typography.get('font_family', 'N/A'):<18} │")
            print(f"   └─────────────────────────────────────────┘")
        else:
            print(f"   ⚠️ No template found")


def demo_formatter_with_sections():
    """Demonstrate section-level design in the formatter."""
    
    print("\n\n" + "=" * 90)
    print("📚 FORMATTER WITH SECTION-LEVEL DESIGN INTELLIGENCE")
    print("=" * 90)
    
    chapter_content = """
# Business Strategy and Corporate Growth

## Market Analysis

The business analysis reveals significant market opportunities in digital transformation. 
Corporate strategy requires careful analysis of enterprise-wide initiatives and organizational 
capabilities. Market research indicates strong demand for innovative business solutions.

## Technical Implementation

The technical platform architecture utilizes modern programming frameworks and advanced 
algorithms. System design employs rigorous software engineering practices with comprehensive 
code testing and deployment automation.

## Creative Solutions

Imagine innovative approaches that combine imagination with technical excellence. 
Creative storytelling enhances user engagement and transforms how customers experience 
the product. Unique vision drives competitive advantage in the marketplace.
"""
    
    # Create formatter with section-level design enabled
    metadata = BookMetadata(
        title="Multi-Dimensional Content Analysis",
        author="Design System",
        publisher="Universal Generator"
    )
    
    formatter = IntelligentBookFormatter(
        metadata=metadata,
        output_dir='output',
        auto_select_design=True,
        design_choice=None
    )
    
    # Ensure section designs are enabled
    formatter.enable_section_designs(True)
    
    # Create chapter
    chapter = ChapterContent(
        number=1,
        title="Business Strategy and Corporate Growth",
        content=chapter_content
    )
    
    # Add chapter (automatically analyzes sections)
    formatter.add_chapter(chapter)
    
    # Get design summary
    summary = formatter.get_section_design_summary(1)
    print("\n" + summary)
    
    print("\n" + "-" * 90)
    print("💡 KEY INSIGHTS:")
    print("-" * 90)
    print("""
The section-level design intelligence:

✨ ADVANTAGES:
1. Contextual Styling - Each section gets the optimal design for its content
2. Visual Consistency - Related content uses similar design families
3. Reader Engagement - Design changes maintain interest without overwhelming
4. Professional Appearance - Automatic design selection ensures quality
5. Unique Documents - Every document becomes visually distinct

🎯 HOW IT WORKS:
1. System analyzes each section title and content
2. Identifies content type: business, technical, academic, creative
3. Selects appropriate design template per section
4. Generates section-specific CSS with matching colors
5. Wraps content with design-aware styling

📊 DESIGN DISTRIBUTION:
- Business sections → Corporate Blue (professional)
- Technical sections → Corporate Blue (technical precision)
- Academic sections → Elegant Minimalist (scholarly)
- Creative sections → Creative Colorful (engaging)
- General sections → Modern Bold (contemporary)
""")


def demo_css_generation():
    """Show CSS generation for section-level styles."""
    
    print("\n\n" + "=" * 90)
    print("🎨 SECTION-LEVEL CSS GENERATION")
    print("=" * 90)
    
    chapter_content = """
# Technology Guide

## Business Overview
Corporate strategy focuses on digital transformation and market expansion.

## System Architecture
The architecture employs microservices with containerized deployment.

## Creative Vision
Imagine innovative solutions that transform industries.
"""
    
    # Analyze
    analysis = multi_design_formatter.process_chapter(
        chapter_content=chapter_content,
        chapter_title="Technology Guide"
    )
    
    # Generate CSS
    from src.section_design_intelligence import section_style_injector
    
    css = section_style_injector.generate_section_css(analysis['section_designs'])
    
    print("\n📝 Generated CSS for Section-Level Styling:")
    print("-" * 90)
    print(css)
    
    print("\n" + "-" * 90)
    print("✅ This CSS provides:")
    print("   • Section-specific border colors matching design templates")
    print("   • Header colors based on content type")
    print("   • Typography adjustments per section")
    print("   • Visual hierarchy through accent colors")
    print("   • Responsive spacing and padding")


if __name__ == "__main__":
    demo_section_analysis()
    demo_formatter_with_sections()
    demo_css_generation()
    
    print("\n\n" + "=" * 90)
    print("✅ SECTION-LEVEL DESIGN INTELLIGENCE DEMONSTRATION COMPLETE")
    print("=" * 90)
    print("""
🚀 NEXT STEPS:
1. Generate PDFs with section-level designs enabled
2. Customize section design selection logic in design_selector.py
3. Add more design templates for specialized content types
4. Create visual examples showing section design variation
5. Document section-aware API for end users
""")
