#!/usr/bin/env python3
"""
Design System Demo - Shows the intelligent design selection in action
"""

import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.design_templates import design_library


def print_design_features():
    """Print detailed features of each design template."""
    
    print("\n" + "=" * 80)
    print("🎨 DESIGN SYSTEM FEATURES")
    print("=" * 80)
    
    templates = design_library.get_all_templates()
    
    for key, template in templates.items():
        print(f"\n{'─' * 80}")
        print(f"📋 {template.name.upper()}")
        print(f"{'─' * 80}")
        
        print(f"\n✨ Description:")
        print(f"   {template.description}")
        
        print(f"\n🎨 Color Scheme:")
        for color_name, color_hex in template.color_scheme.items():
            print(f"   • {color_name:12s}: {color_hex}")
        
        print(f"\n📝 Typography:")
        for font_name, font_val in template.typography.items():
            if isinstance(font_val, dict):
                print(f"   • {font_name}:")
                for sub_key, sub_val in font_val.items():
                    print(f"      - {sub_key}: {sub_val}")
            else:
                print(f"   • {font_name}: {font_val}")
        
        print(f"\n🎯 Style Type: {template.style_type}")
        print(f"📊 Key Features:")
        
        # Show key features based on style type
        features = {
            'bold': [
                '✓ Bold gradient headers',
                '✓ Rounded corners',
                '✓ Box shadows',
                '✓ Modern sans-serif fonts',
                '✓ Vibrant accent colors'
            ],
            'minimalist': [
                '✓ Clean lines',
                '✓ Serif typography (Georgia)',
                '✓ Minimal borders',
                '✓ Subtle shadows',
                '✓ Professional book aesthetic'
            ],
            'corporate': [
                '✓ Professional styling',
                '✓ Corporate color scheme',
                '✓ Straight lines',
                '✓ Business-focused design',
                '✓ Calibri/Arial fonts'
            ],
            'modern': [
                '✓ Vibrant multi-colors',
                '✓ Circular design elements',
                '✓ Modern sans-serif',
                '✓ Engaging layout',
                '✓ Gradient accents'
            ]
        }
        
        for feature in features.get(template.style_type, []):
            print(f"   {feature}")


def print_selection_logic():
    """Print the intelligent selection logic."""
    
    print("\n" + "=" * 80)
    print("🧠 INTELLIGENT DESIGN SELECTION LOGIC")
    print("=" * 80)
    
    selection_map = {
        'academic': {
            'template': 'elegant_minimalist',
            'reason': 'Clean, professional design for scholarly content',
            'triggers': ['research', 'methodology', 'analysis', 'academic', 'scholarly'],
            'suitable_for': ['textbooks', 'research papers', 'academic books', 'dissertations']
        },
        'business': {
            'template': 'corporate_blue',
            'reason': 'Professional corporate design for business content',
            'triggers': ['business', 'management', 'strategy', 'corporate', 'enterprise'],
            'suitable_for': ['business guides', 'management books', 'corporate manuals', 'strategic guides']
        },
        'creative': {
            'template': 'creative_colorful',
            'reason': 'Vibrant, engaging design for creative content',
            'triggers': ['story', 'fiction', 'creative', 'art', 'novel', 'narrative'],
            'suitable_for': ['fiction books', 'art books', 'creative guides', 'illustrated works']
        },
        'technical': {
            'template': 'corporate_blue',
            'reason': 'Professional technical design for programming and systems',
            'triggers': ['technical', 'programming', 'software', 'development', 'code'],
            'suitable_for': ['programming books', 'technical guides', 'system documentation']
        },
        'general': {
            'template': 'modern_bold',
            'reason': 'Contemporary design for general content',
            'triggers': ['default fallback'],
            'suitable_for': ['general books', 'mixed content', 'undefined genres']
        }
    }
    
    for content_type, info in selection_map.items():
        print(f"\n{content_type.upper()} CONTENT")
        print(f"{'─' * 80}")
        print(f"   Template: {info['template']}")
        print(f"   Reason: {info['reason']}")
        print(f"   Keywords Detected: {', '.join(info['triggers'])}")
        print(f"   Suitable For:")
        for doc_type in info['suitable_for']:
            print(f"      • {doc_type}")


def print_usage_guide():
    """Print usage guide for the design system."""
    
    print("\n" + "=" * 80)
    print("📖 USAGE GUIDE")
    print("=" * 80)
    
    print("""
AUTOMATIC DESIGN SELECTION (Recommended):
──────────────────────────────────────────
# System analyzes content and selects best design automatically
formatter = IntelligentBookFormatter(
    metadata=metadata,
    auto_select_design=True  # Default: True
)

MANUAL DESIGN SELECTION:
──────────────────────
# Specify exact design template
formatter = IntelligentBookFormatter(
    metadata=metadata,
    design_choice='corporate_blue',
    auto_select_design=False
)

SWITCHING DESIGNS:
──────────────────
# Change design after formatter creation
formatter.set_design('elegant_minimalist')

LISTING AVAILABLE DESIGNS:
──────────────────────────
# See all available templates and metadata
designs = formatter.list_available_designs()
for design in designs:
    print(f"{design['name']}: {design['description']}")

DESIGN ANALYSIS:
────────────────
# Analyze content to see why a design was selected
from src.design_selector import design_selector

analysis = design_selector.analyze_content(
    title='My Book Title',
    content_sample='Sample content here...'
)

print(f"Selected: {analysis['template']}")
print(f"Reasoning: {analysis['reasoning']}")
""")


def print_comparison_matrix():
    """Print a comparison matrix of all designs."""
    
    print("\n" + "=" * 80)
    print("📊 DESIGN COMPARISON MATRIX")
    print("=" * 80)
    
    templates = design_library.get_all_templates()
    
    print("\nTemplate Characteristics:")
    print("─" * 80)
    
    # Create a simple comparison
    comparison = []
    for key, template in templates.items():
        comparison.append({
            'name': template.name,
            'style': template.style_type,
            'primary': template.color_scheme.get('primary', 'N/A'),
            'accent': template.color_scheme.get('accent', 'N/A'),
            'typography': template.typography.get('font_family', 'N/A')
        })
    
    # Print header
    print(f"{'Name':<25} {'Style':<12} {'Primary':<10} {'Accent':<10} {'Font':<20}")
    print("─" * 80)
    
    # Print rows
    for item in comparison:
        print(f"{item['name']:<25} {item['style']:<12} {item['primary']:<10} {item['accent']:<10} {item['typography']:<20}")
    
    print("\n✨ Use Modern Bold for: Contemporary, forward-thinking content")
    print("✨ Use Elegant Minimalist for: Professional, academic, scholarly work")
    print("✨ Use Corporate Blue for: Business, technical, professional documents")
    print("✨ Use Creative Colorful for: Engaging, creative, illustrated content")


if __name__ == "__main__":
    print_design_features()
    print_selection_logic()
    print_usage_guide()
    print_comparison_matrix()
    
    print("\n" + "=" * 80)
    print("✅ DESIGN SYSTEM READY FOR USE")
    print("=" * 80)
