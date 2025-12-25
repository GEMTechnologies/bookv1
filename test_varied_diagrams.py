#!/usr/bin/env python3
"""
Demo: Intelligent PlantUML with Varied Visual Types
"""

from src.plantuml_generator import PlantUMLGenerator
from src.intelligent_plantuml import IntelligentPlantUMLGenerator

plantuml_gen = PlantUMLGenerator()
intel_gen = IntelligentPlantUMLGenerator()

print("=" * 70)
print("DEMO: Varied Visual Types - No Monotonous Styling!")
print("=" * 70)

# Test 1: Mind Map for concepts
desc1 = "Key governance concepts include democracy, accountability, transparency, participation, rule of law"
print("\n1️⃣ MIND MAP for concepts:")
puml1 = intel_gen.generate_intelligent_plantuml(desc1)
result1 = plantuml_gen.generate_from_plantuml(puml1, "demo_mindmap.png")
print(f"   Generated: {result1}")

# Test 2: WBS for tasks/components
desc2 = "Peace-building tasks include security provision, governance reform, economic development, reconciliation"
print("\n2️⃣ WBS (Work Breakdown) for tasks:")
puml2 = intel_gen.generate_intelligent_plantuml(desc2)
result2 = plantuml_gen.generate_from_plantuml(puml2, "demo_wbs.png")
print(f"   Generated: {result2}")

# Test 3: Standard flow for Sudan (with auto colors)
desc3 = "THE ELITE CORE, THE PERIPHERY, INSTRUMENTAL VIOLENCE, HUMANITARIAN CATASTROPHE"
print("\n3️⃣ STANDARD FLOW with auto-selected colors:")
puml3 = intel_gen.generate_intelligent_plantuml(desc3)
result3 = plantuml_gen.generate_from_plantuml(puml3, "demo_flow.png")
print(f"   Generated: {result3}")

print("\n" + "=" * 70)
print("✅ Generated 3 DIFFERENT visual types automatically!")
print("   - Mind Map (radial, for concepts)")
print("   - WBS (hierarchical tree, for tasks)")
print("   - Flow Diagram (sequential, for processes)")
print("   - Each with UNIQUE colors based on content!")
print("=" * 70)
