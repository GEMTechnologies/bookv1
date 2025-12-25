#!/usr/bin/env python3
"""
Test PlantUML Generator with Sudan Conflict Framework
"""

from src.plantuml_generator import PlantUMLGenerator

# Initialize generator
gen = PlantUMLGenerator()

# Create the exact Sudan conflict framework the user requested
plantuml_code = """@startuml
skinparam backgroundColor white
skinparam defaultFontName Arial
skinparam rectangleFontSize 12
skinparam rectangleBorderColor #1e40af
skinparam rectangleBackgroundColor #dbeafe
skinparam arrowColor #1e40af
skinparam arrowFontSize 10

rectangle "THE ELITE CORE\\n(Khartoum-based)" as elite
rectangle "THE PERIPHERY\\n(Darfur, Kordofan,\\nBlue Nile, South)" as periphery  
rectangle "INSTRUMENTAL VIOLENCE\\n(RSF vs. SAF / Proxy Wars)" as violence
rectangle "HUMANITARIAN\\nCATASTROPHE" as crisis

elite -down-> periphery : A. EXCLUSION\\nPolitical & Economic
periphery -down-> violence : B. MILITARIZATION\\nState-sponsored militias
violence -down-> crisis : C. DISPLACEMENT &\\nRESOURCE COMPETITION
periphery -up-> elite : D. ARMED\\nRESISTANCE
violence -up-> elite : E. FRACTURED\\nSTATE

@enduml
"""

print("Generating Sudan Conflict Framework with PlantUML...")
print("=" * 60)

result = gen.generate_from_plantuml(plantuml_code, "sudan_conflict_framework.png")

if result:
    print(f"✅ SUCCESS! Generated: {result}")
    print("\nThis diagram shows:")
    print("  - THE ELITE CORE at top")
    print("  - Hierarchical flow with labeled arrows")
    print("  - FEEDBACK LOOPS (D. ARMED RESISTANCE, E. FRACTURED STATE)")
    print("  - FREE - No API costs!")
else:
    print("❌ Generation failed - check errors above")
