#!/usr/bin/env python3
"""
Comprehensive test for:
1. Intelligent image insertion
2. Table formatting
3. ASCII diagram conversion to SVG
"""

import os
import sys

def test_content_features():
    print("🧪 Testing Content Features: Images, Tables, ASCII Diagrams")
    print("=" * 70)
    
    # Create test output directory
    test_dir = "test_output_features"
    os.makedirs(test_dir, exist_ok=True)
    
    # Create comprehensive test content
    test_content = """## Chapter 1: Testing Visual Elements

This chapter tests the intelligent formatting of images, tables, and diagrams.

### 1.1 Image Intelligence Testing

The image service should intelligently fetch relevant images for various descriptions:

[IMAGE: Map of South Sudan showing the 10 states]

[IMAGE: President Salva Kiir Mayardit]

[IMAGE: United Nations peacekeeping forces in South Sudan]

### 1.2 Table Formatting

Tables should be professionally styled with zebra striping and proper headers.

| State | Capital | Population (2020) | Area (km²) |
|-------|---------|-------------------|------------|
| Central Equatoria | Juba | 1,200,000 | 43,033 |
| Eastern Equatoria | Torit | 906,126 | 82,542 |
| Western Equatoria | Yambio | 619,029 | 79,343 |
| Jonglei | Bor | 1,358,602 | 122,581 |
| Unity | Bentiu | 799,186 | 35,956 |

**Table 1.1**: Population and area statistics for selected South Sudan states.

### 1.3 ASCII Diagram Conversion

ASCII diagrams should be converted to professional SVG graphics.

#### Flowchart Example

```
    ┌─────────────────┐
    │  Peace Talks    │
    │   Begin         │
    └────────┬────────┘
             │
             ▼
    ┌─────────────────┐
    │  Negotiations   │
    │   (6 months)    │
    └────────┬────────┘
             │
             ▼
    ┌─────────────────┐
    │  Agreement      │
    │   Signed        │
    └────────┬────────┘
             │
             ▼
    ┌─────────────────┐
    │ Implementation  │
    │   Phase         │
    └─────────────────┘
```

#### Process Diagram

[FLOWCHART: Peace Agreement Process - Ceasefire → Negotiations → Agreement → Implementation → Monitoring]

#### Timeline

[TIMELINE: South Sudan Independence - Declaration of Independence (2011) → First Civil Conflict (2013) → Peace Agreement (2018) → Current Transition (2024)]

#### Venn Diagram

[VENN: Conflict Resolution Approaches - Traditional Justice, Modern Legal Systems, Restorative Justice]

#### Organizational Structure

[ORG_CHART: Government of South Sudan - President → Vice Presidents → Council of Ministers]

### 1.4 Complex Table with Statistics

Here's a more complex table testing various data types:

| Year | GDP Growth (%) | Inflation (%) | Oil Revenue ($M) | Status |
|------|----------------|---------------|------------------|--------|
| 2015 | -12.3 | 52.8 | 1,234 | Crisis |
| 2016 | -6.1 | 380.0 | 567 | Severe |
| 2017 | 1.4 | 187.9 | 890 | Recovery |
| 2018 | 3.2 | 83.5 | 1,145 | Improving |
| 2019 | 8.6 | 51.2 | 1,678 | Stable |
| 2020 | -4.9 | 29.7 | 456 | Pandemic Impact |

**Table 1.2**: Economic indicators for South Sudan (2015-2020).

### 1.5 Matrix Diagram

[MATRIX: SWOT Analysis of South Sudan Development - Strengths: Natural Resources, Young Population; Weaknesses: Infrastructure Gap, Limited Education; Opportunities: Regional Trade, Oil Production; Threats: Climate Change, Regional Instability]

### 1.6 Pyramid Hierarchy

[PYRAMID: Governance Levels - National Government, State Governments, County Administrations, Payam Leadership, Boma Communities]

### 1.7 Additional Images

[IMAGE: Oil fields in South Sudan]

[IMAGE: Humanitarian aid distribution in refugee camps]

### 1.8 Cycle Diagram

[CYCLE: Conflict Cycle in South Sudan - Tension Building → Conflict Outbreak → Humanitarian Crisis → Peace Negotiations → Fragile Peace → Tension Building]

## Conclusion

This chapter has demonstrated:
- ✓ Intelligent image insertion with context-aware search
- ✓ Professional table formatting with proper styling
- ✓ ASCII diagram conversion to vector graphics (SVG)
- ✓ Various diagram types: flowcharts, timelines, Venn, org charts, matrices, pyramids, cycles
"""

    # Write test content
    test_file = f"{test_dir}/Section_1_Features.md"
    with open(test_file, "w", encoding="utf-8") as f:
        f.write(test_content)
    
    print(f"✅ Created test content: {test_file}")
    print(f"   - Multiple image placeholders")
    print(f"   - 2 formatted tables")
    print(f"   - 1 ASCII flowchart")
    print(f"   - 7 diagram tags (FLOWCHART, TIMELINE, VENN, ORG_CHART, MATRIX, PYRAMID, CYCLE)")
    
    # Generate PDF with all features enabled
    print(f"\n📚 Generating PDF with full feature testing...")
    
    from src.export_manager import export_to_professional_pdf
    
    pdf_path = export_to_professional_pdf(
        output_dir=test_dir,
        title="Content Features Test",
        author="Books System",
        subtitle="Testing Images, Tables, and Diagrams",
        use_images=False,  # Set to True if you have API keys configured
        use_diagrams=True   # Enable diagram generation
    )
    
    if pdf_path and os.path.exists(pdf_path):
        file_size = os.path.getsize(pdf_path) / 1024
        print("\n" + "=" * 70)
        print("✅ SUCCESS! Feature Test PDF Generated!")
        print("=" * 70)
        print(f"📄 File: {pdf_path}")
        print(f"📊 Size: {file_size:.1f} KB")
        print("\n🔍 Please verify the following in the PDF:")
        print("   📸 Images:")
        print("      • Image placeholders are properly styled")
        print("      • Figure captions are numbered and formatted")
        print("   📊 Tables:")
        print("      • Tables have proper headers with blue background")
        print("      • Zebra striping on table rows")
        print("      • Table captions are present")
        print("   📐 Diagrams:")
        print("      • ASCII art converted to SVG (if detected)")
        print("      • Diagram tags converted to professional graphics")
        print("      • Flowcharts, timelines, Venn, org charts rendered")
        print("      • Color schemes match academic theme")
        print("   📄 Page Numbers:")
        print("      • 18pt bold white on blue semi-circle")
        print("      • Positioned at bottom-right edge")
        print("=" * 70)
        
        # Check what was actually generated
        print("\n📁 Generated Files:")
        for file in os.listdir(test_dir):
            if file.endswith(('.svg', '.png', '.jpg')):
                print(f"   🖼️  {file}")
        
        # Check diagram directory
        diagram_dir = os.path.join(test_dir, "diagrams")
        if os.path.exists(diagram_dir):
            diagrams = os.listdir(diagram_dir)
            if diagrams:
                print(f"\n📊 Generated Diagrams ({len(diagrams)}):")
                for diagram in diagrams[:10]:  # Show first 10
                    print(f"   📐 {diagram}")
                if len(diagrams) > 10:
                    print(f"   ... and {len(diagrams) - 10} more")
        
        return True
    else:
        print("\n❌ FAILED: PDF generation failed")
        return False

if __name__ == "__main__":
    success = test_content_features()
    sys.exit(0 if success else 1)
