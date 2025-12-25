#!/usr/bin/env python3
"""
Test script: Design System - Generate beautiful documents with intelligent design selection
"""

import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.intelligent_book_formatter import IntelligentBookFormatter, BookMetadata, ChapterContent
from src.design_templates import design_library
from src.design_selector import design_selector


def test_design_system():
    """Test the intelligent design system with sample content."""
    
    print("=" * 70)
    print("🎨 DESIGN SYSTEM TEST")
    print("=" * 70)
    
    # 1. List available designs
    print("\n📋 Available Designs:")
    print("-" * 70)
    templates_dict = design_library.get_all_templates()
    for key, template in templates_dict.items():
        metadata = template.get_metadata()
        print(f"• {template.name} (key: {key})")
        print(f"   Description: {template.description}")
        print(f"   Style: {template.style_type}")
        print(f"   Primary Color: {template.color_scheme.get('primary', 'N/A')}")
        print()
    
    # 2. Test design selector with different content types
    print("\n🧠 Intelligent Design Selection:")
    print("-" * 70)
    
    test_cases = [
        {
            'title': 'Research Methodology in Modern Science',
            'content': 'This research explores the application of machine learning algorithms to scientific analysis. '
                      'We employ a rigorous methodology combining quantitative analysis, statistical testing, and peer review. '
                      'The study examines the intersection of data science and academic research.',
            'expected': 'elegant_minimalist'
        },
        {
            'title': 'Digital Marketing Strategy 2024',
            'content': 'Our business strategy focuses on market expansion and enterprise growth. '
                      'We implement strategic initiatives across organizational units, manage corporate resources efficiently, '
                      'and drive sustainable business value through data-driven decision making.',
            'expected': 'corporate_blue'
        },
        {
            'title': 'Creative Design System',
            'content': 'Imagine a world where creative possibilities are endless. Our innovative approach combines imagination '
                      'with unique artistic vision. We create stories that inspire, imagine worlds that amaze, and innovate '
                      'solutions that transform industries.',
            'expected': 'creative_colorful'
        }
    ]
    
    for case in test_cases:
        analysis = design_selector.analyze_content(
            title=case['title'],
            content_sample=case['content']
        )
        
        template_key = analysis['template']
        template = design_library.get_template(template_key)
        
        print(f"\n📚 Title: {case['title']}")
        print(f"   Selected Design: {template.name}")
        print(f"   Reasoning: {analysis['reasoning']}")
        print(f"   Content Type: {analysis['content_type']}")
        print(f"   Is Formal: {analysis['is_formal']}")
        print(f"   Is Creative: {analysis['is_creative']}")
        
        if template_key == case['expected']:
            print(f"   ✅ Correct selection (expected: {case['expected']})")
        else:
            print(f"   ⚠️ Different selection (expected: {case['expected']}, got: {template_key})")
    
    # 3. Generate sample PDFs with each design
    print("\n\n📄 Generating Sample PDFs with All Designs:")
    print("-" * 70)
    
    # Create sample content
    sample_content = """
# Introduction

This is a sample chapter demonstrating the design system capabilities. Each design template can be applied 
to create beautifully formatted documents with professional styling.

## Key Features

- Multiple design templates for different content types
- Intelligent automatic design selection
- Professional color schemes and typography
- Consistent formatting across all templates

## Design Templates Available

1. **Modern Bold** - Contemporary corporate design with gradients and modern aesthetics
2. **Elegant Minimalist** - Clean book aesthetic with serif typography
3. **Corporate Blue** - Professional business design with corporate colors
4. **Creative Colorful** - Vibrant and engaging design for creative content

## How It Works

The system analyzes your content and automatically selects the most appropriate design template. 
You can also manually override the selection if needed.
"""
    
    design_keys = ['modern_bold', 'elegant_minimalist', 'corporate_blue', 'creative_colorful']
    
    for design_key in design_keys:
        print(f"\n🎨 Generating: {design_key}")
        
        # Create metadata
        metadata = BookMetadata(
            title=f"Sample Document - {design_key}",
            author="Design System Test",
            publisher="Universal Content Generator"
        )
        
        # Create formatter
        formatter = IntelligentBookFormatter(
            metadata=metadata,
            output_dir='output',
            design_choice=design_key,
            auto_select_design=False
        )
        
        # Add chapter
        chapter = ChapterContent(
            number=1,
            title="Design Demonstration",
            content=sample_content
        )
        formatter.add_chapter(chapter)
        
        # Generate PDF
        filename = f"sample_{design_key}.pdf"
        try:
            pdf_path = formatter.generate_pdf(filename)
            print(f"   ✅ Generated: {pdf_path}")
        except Exception as e:
            print(f"   ❌ Error generating PDF: {e}")
    
    # 4. Test auto-selection
    print("\n\n🤖 Testing Auto-Selection:")
    print("-" * 70)
    
    academic_content = """
This study investigates the application of machine learning algorithms to environmental science. 
Our methodology incorporates rigorous statistical analysis and peer review processes. The research 
demonstrates significant academic contributions to the field.
"""
    
    print("\nCreating formatter with auto-selection enabled...")
    metadata = BookMetadata(
        title="Auto-Selected Design Example",
        author="System Test"
    )
    
    formatter = IntelligentBookFormatter(
        metadata=metadata,
        output_dir='output',
        auto_select_design=True
    )
    
    chapter = ChapterContent(
        number=1,
        title="Automatic Selection Demo",
        content=academic_content
    )
    formatter.add_chapter(chapter)
    
    try:
        pdf_path = formatter.generate_pdf("sample_auto_selected.pdf")
        print(f"✅ Auto-selected design PDF generated: {pdf_path}")
        if formatter.selected_template:
            print(f"   Selected Template: {formatter.selected_template.name}")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    print("\n" + "=" * 70)
    print("✅ DESIGN SYSTEM TEST COMPLETE")
    print("=" * 70)


if __name__ == "__main__":
    test_design_system()
