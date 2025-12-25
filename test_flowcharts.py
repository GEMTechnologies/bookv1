#!/usr/bin/env python3
"""
Test flowcharts and diagrams with real images.
"""

import os
import sys

def test_flowcharts():
    print("📊 Testing Flowcharts and Mixed Content")
    print("=" * 70)
    
    test_dir = "test_flowcharts"
    os.makedirs(test_dir, exist_ok=True)
    
    content = """## Chapter 4: Governance Processes

### 4.1 Legislative Process

The legislative process in South Sudan involves multiple stages of review and approval, ensuring democratic participation and checks on executive power.

[FLOWCHART: Legislative Process - Bill Proposal → Committee Review → Parliamentary Debate → Voting → Presidential Approval → Law Enacted]

Following the flowchart above, we can see that each bill must pass through rigorous scrutiny. The committee review stage is particularly critical, as specialized committees examine the technical and legal aspects of proposed legislation. This multi-stage process helps prevent hasty legislation and ensures adequate deliberation.

### 4.2 Peace Agreement Implementation

[IMAGE: African diplomatic meeting]

The implementation of peace agreements follows a structured timeline with specific benchmarks and monitoring mechanisms. International observers play a crucial role in verifying compliance with agreed-upon terms.

[TIMELINE: R-ARCSS Milestones - Signing (Sep 2018) → Transitional Government Formation (Feb 2020) → Security Arrangements (Ongoing) → Elections (Scheduled 2024)]

Each milestone represents critical progress toward lasting peace and democratic governance. The timeline illustrates both achievements and challenges in the implementation process.

### 4.3 State Governance Structure

[PYRAMID: Administrative Hierarchy - National Government → State Governments → County Administrations → Payam Leadership → Boma Communities]

This hierarchical structure reflects both modern administrative principles and traditional governance systems. Power flows from the national level down to local communities, though in practice, the relationship is more complex with bidirectional influences.

### 4.4 Conflict Resolution Mechanisms

[IMAGE: Business meeting discussion]

South Sudan employs both traditional and modern mechanisms for resolving disputes, creating a hybrid system that draws on customary law and statutory courts.

[VENN: Justice Systems - Traditional Courts (Community-based, Customary law) | Statutory Courts (National law, Formal procedures) | Hybrid Mechanisms (Both systems)]

The overlap between traditional and statutory systems creates opportunities for flexible, culturally-appropriate solutions while maintaining legal standards.

### 4.5 Decision-Making Process

[ORG_CHART: Government Structure - President → Vice Presidents (5) → Council of Ministers → State Governors]

The organizational chart shows the formal hierarchy, though actual decision-making often involves complex negotiations between ethnic groups, political factions, and regional interests.

### 4.6 Economic Development Cycle

[IMAGE: African agricultural field]

Economic development in South Sudan follows cyclical patterns influenced by agricultural seasons, oil production fluctuations, and peace agreement implementation.

[CYCLE: Development Cycle - Planning → Investment → Implementation → Monitoring → Evaluation → Planning]

This continuous cycle ensures that development programs adapt to changing circumstances and incorporate lessons learned from previous initiatives.

### 4.7 Regional Comparison

[MATRIX: Regional Stability Analysis - 
Strengths: Natural Resources, Young Population | 
Weaknesses: Infrastructure Gap, Limited Education | 
Opportunities: Regional Trade, Oil Production | 
Threats: Climate Change, Regional Instability]

The SWOT matrix provides a snapshot of South Sudan's position relative to regional peers, highlighting both challenges and opportunities.

[IMAGE: African city skyline]

Urban development in major cities like Juba represents both progress and inequality, with modern infrastructure contrasting against informal settlements.

## Conclusion

These governance processes and frameworks demonstrate the complexity of state-building in post-conflict environments. Success requires balancing traditional and modern systems, managing diverse stakeholder interests, and maintaining momentum despite significant challenges.
"""

    # Write content
    section_file = f"{test_dir}/Section_4_Processes.md"
    with open(section_file, "w", encoding="utf-8") as f:
        f.write(content)
    
    print(f"✅ Created flowchart test content")
    print(f"   📊 6 diagrams (flowchart, timeline, pyramid, venn, org chart, cycle, matrix)")
    print(f"   📸 4 general images (no portraits)")
    
    # Generate PDF
    print(f"\n📚 Generating PDF with diagrams and images...")
    
    from src.export_manager import export_to_professional_pdf
    
    pdf_path = export_to_professional_pdf(
        output_dir=test_dir,
        title="Governance Processes",
        author="Political Science",
        subtitle="Flowcharts and Frameworks",
        use_images=True,      # Try to fetch real images
        use_diagrams=True     # Generate diagrams
    )
    
    if pdf_path and os.path.exists(pdf_path):
        file_size = os.path.getsize(pdf_path) / 1024
        print("\n" + "=" * 70)
        print("✅ SUCCESS! Flowchart Test PDF Generated!")
        print("=" * 70)
        print(f"📄 File: {pdf_path}")
        print(f"📊 Size: {file_size:.1f} KB")
        print(f"\n📊 Check:")
        print(f"   ✓ 6 different diagram types visible")
        print(f"   ✓ All diagrams float (left or right)")
        print(f"   ✓ Text wraps around diagrams")
        print(f"   ✓ 4 real photos if APIs work")
        print(f"   ✓ No circular images (portraits only)")
        print("=" * 70)
        
        # Open PDF
        os.system(f"xdg-open '{pdf_path}'")
        return True
    else:
        print("\n❌ PDF generation failed")
        return False

if __name__ == "__main__":
    success = test_flowcharts()
    sys.exit(0 if success else 1)
