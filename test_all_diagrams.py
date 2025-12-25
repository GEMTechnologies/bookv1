#!/usr/bin/env python3
"""
Test all diagram types in the visualization service.
"""

import sys
import os

# Add parent to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.visualization_service import VisualizationService, DiagramType

def test_all_diagrams():
    """Test all diagram types."""
    print("=" * 60)
    print("Testing All Diagram Types")
    print("=" * 60)
    
    service = VisualizationService(scheme="south_sudan")
    
    results = {}
    
    # 1. Flowchart
    print("\n1. Testing FLOWCHART...")
    try:
        path = service.create_diagram(
            "1. Problem identification\n2. Literature review\n3. Data collection\n4. Analysis\n5. Conclusions",
            DiagramType.FLOWCHART,
            title="Research Methodology Process"
        )
        results['flowchart'] = '✅ PASS' if os.path.exists(path) else '❌ FAIL'
        print(f"   {results['flowchart']}: {path}")
    except Exception as e:
        results['flowchart'] = f'❌ ERROR: {e}'
        print(f"   {results['flowchart']}")
    
    # 2. Timeline
    print("\n2. Testing TIMELINE...")
    try:
        path = service.create_diagram(
            "2005: CPA signed\n2011: Independence\n2013: Civil war\n2015: ARCSS\n2018: R-ARCSS",
            DiagramType.TIMELINE,
            title="South Sudan Peace Timeline"
        )
        results['timeline'] = '✅ PASS' if os.path.exists(path) else '❌ FAIL'
        print(f"   {results['timeline']}: {path}")
    except Exception as e:
        results['timeline'] = f'❌ ERROR: {e}'
        print(f"   {results['timeline']}")
    
    # 3. Pyramid/Hierarchy
    print("\n3. Testing PYRAMID...")
    try:
        path = service.create_diagram(
            "Strategic Goals\nOperational Plans\nTactical Actions\nDaily Tasks",
            DiagramType.PYRAMID,
            title="Organizational Hierarchy"
        )
        results['pyramid'] = '✅ PASS' if os.path.exists(path) else '❌ FAIL'
        print(f"   {results['pyramid']}: {path}")
    except Exception as e:
        results['pyramid'] = f'❌ ERROR: {e}'
        print(f"   {results['pyramid']}")
    
    # 4. Org Chart
    print("\n4. Testing ORG_CHART...")
    try:
        path = service.create_diagram(
            "Government Structure",
            DiagramType.ORG_CHART,
            title="South Sudan Government"
        )
        results['org_chart'] = '✅ PASS' if os.path.exists(path) else '❌ FAIL'
        print(f"   {results['org_chart']}: {path}")
    except Exception as e:
        results['org_chart'] = f'❌ ERROR: {e}'
        print(f"   {results['org_chart']}")
    
    # 5. Framework
    print("\n5. Testing FRAMEWORK...")
    try:
        path = service.create_diagram(
            "1. Governance\n2. Security\n3. Economy\n4. Social Services\n5. Infrastructure",
            DiagramType.FRAMEWORK,
            title="Development Framework"
        )
        results['framework'] = '✅ PASS' if os.path.exists(path) else '❌ FAIL'
        print(f"   {results['framework']}: {path}")
    except Exception as e:
        results['framework'] = f'❌ ERROR: {e}'
        print(f"   {results['framework']}")
    
    # 6. Venn Diagram (2 sets)
    print("\n6. Testing VENN (2 sets)...")
    try:
        svg = service.generate_venn_2(
            "Government Policy",
            "Community Needs",
            title="Policy-Community Alignment"
        )
        path = service._get_cache_path("venn2_test", "venn")
        with open(path, 'w') as f:
            f.write(svg)
        results['venn_2'] = '✅ PASS' if os.path.exists(path) else '❌ FAIL'
        print(f"   {results['venn_2']}: {path}")
    except Exception as e:
        results['venn_2'] = f'❌ ERROR: {e}'
        print(f"   {results['venn_2']}")
    
    # 7. Venn Diagram (3 sets)
    print("\n7. Testing VENN (3 sets)...")
    try:
        svg = service.generate_venn_3(
            "Economic Development",
            "Social Welfare",
            "Environmental Protection",
            title="Sustainable Development Goals"
        )
        path = service._get_cache_path("venn3_test", "venn")
        with open(path, 'w') as f:
            f.write(svg)
        results['venn_3'] = '✅ PASS' if os.path.exists(path) else '❌ FAIL'
        print(f"   {results['venn_3']}: {path}")
    except Exception as e:
        results['venn_3'] = f'❌ ERROR: {e}'
        print(f"   {results['venn_3']}")
    
    # 8. Matrix Diagram
    print("\n8. Testing MATRIX...")
    try:
        svg = service.generate_matrix(
            ["High Priority, High Urgency",
             "High Priority, Low Urgency",
             "Low Priority, High Urgency", 
             "Low Priority, Low Urgency"],
            title="Priority Matrix",
            x_labels=("Low Urgency", "High Urgency"),
            y_labels=("Low Priority", "High Priority")
        )
        path = service._get_cache_path("matrix_test", "matrix")
        with open(path, 'w') as f:
            f.write(svg)
        results['matrix'] = '✅ PASS' if os.path.exists(path) else '❌ FAIL'
        print(f"   {results['matrix']}: {path}")
    except Exception as e:
        results['matrix'] = f'❌ ERROR: {e}'
        print(f"   {results['matrix']}")
    
    # 9. Cycle Diagram
    print("\n9. Testing CYCLE...")
    try:
        svg = service.generate_cycle(
            ["Plan", "Implement", "Monitor", "Evaluate", "Adjust"],
            title="Policy Development Cycle"
        )
        path = service._get_cache_path("cycle_test", "cycle")
        with open(path, 'w') as f:
            f.write(svg)
        results['cycle'] = '✅ PASS' if os.path.exists(path) else '❌ FAIL'
        print(f"   {results['cycle']}: {path}")
    except Exception as e:
        results['cycle'] = f'❌ ERROR: {e}'
        print(f"   {results['cycle']}")
    
    # 10. Comparison Diagram
    print("\n10. Testing COMPARISON...")
    try:
        svg = service.generate_comparison(
            {"title": "Centralized Government", "items": ["Clear chain of command", "Fast decisions", "Uniform policy"]},
            {"title": "Decentralized Government", "items": ["Local autonomy", "Community input", "Regional flexibility"]},
            title="Government Structure Comparison"
        )
        path = service._get_cache_path("comparison_test", "comparison")
        with open(path, 'w') as f:
            f.write(svg)
        results['comparison'] = '✅ PASS' if os.path.exists(path) else '❌ FAIL'
        print(f"   {results['comparison']}: {path}")
    except Exception as e:
        results['comparison'] = f'❌ ERROR: {e}'
        print(f"   {results['comparison']}")
    
    # 11. Process Diagram
    print("\n11. Testing PROCESS...")
    try:
        svg = service.generate_process(
            ["Input", "Processing", "Validation", "Output", "Feedback"],
            title="Data Processing Pipeline"
        )
        path = service._get_cache_path("process_test", "process")
        with open(path, 'w') as f:
            f.write(svg)
        results['process'] = '✅ PASS' if os.path.exists(path) else '❌ FAIL'
        print(f"   {results['process']}: {path}")
    except Exception as e:
        results['process'] = f'❌ ERROR: {e}'
        print(f"   {results['process']}")
    
    # 12. South Sudan Government Structure (special)
    print("\n12. Testing SOUTH SUDAN GOVERNMENT STRUCTURE...")
    try:
        svg = service.generate_south_sudan_government_structure()
        path = service._get_cache_path("ss_govt", "orgchart")
        with open(path, 'w') as f:
            f.write(svg)
        results['ss_govt'] = '✅ PASS' if os.path.exists(path) else '❌ FAIL'
        print(f"   {results['ss_govt']}: {path}")
    except Exception as e:
        results['ss_govt'] = f'❌ ERROR: {e}'
        print(f"   {results['ss_govt']}")
    
    # 13. South Sudan States Legend
    print("\n13. Testing SOUTH SUDAN STATES LEGEND...")
    try:
        svg = service.generate_south_sudan_states_map_legend()
        path = service._get_cache_path("ss_states", "legend")
        with open(path, 'w') as f:
            f.write(svg)
        results['ss_states'] = '✅ PASS' if os.path.exists(path) else '❌ FAIL'
        print(f"   {results['ss_states']}: {path}")
    except Exception as e:
        results['ss_states'] = f'❌ ERROR: {e}'
        print(f"   {results['ss_states']}")
    
    # Summary
    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)
    passed = sum(1 for v in results.values() if v.startswith('✅'))
    total = len(results)
    print(f"\n{passed}/{total} tests passed\n")
    
    for name, result in results.items():
        print(f"  {name.ljust(15)}: {result}")
    
    print(f"\n📁 Output: {service.output_dir}")
    
    # List generated files
    files = os.listdir(service.output_dir)
    print(f"   {len(files)} SVG files generated")
    
    return passed == total


if __name__ == "__main__":
    success = test_all_diagrams()
    sys.exit(0 if success else 1)
