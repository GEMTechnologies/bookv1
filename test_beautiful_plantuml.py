#!/usr/bin/env python3
"""
Beautiful PlantUML Diagram - Compatible Version
"""

from src.plantuml_generator import PlantUMLGenerator

gen = PlantUMLGenerator()

# Beautiful diagram with colors and shadows
beautiful_plantuml = """@startuml

skinparam shadowing true
skinparam backgroundColor white
skinparam roundcorner 15

skinparam rectangle {
    BackgroundColor #3498db
    BorderColor #2c3e50
    BorderThickness 3
    FontColor white
    FontSize 13
    FontStyle bold
}

skinparam arrow {
    Color #34495e
    Thickness 3
}

rectangle "THE ELITE CORE\\n(Khartoum-based)" as elite #e74c3c
rectangle "THE PERIPHERY\\n(Darfur, Kordofan,\\nBlue Nile, South)" as periphery #f39c12  
rectangle "INSTRUMENTAL VIOLENCE\\n(RSF vs. SAF)" as violence #9b59b6
rectangle "HUMANITARIAN CATASTROPHE" as crisis #c0392b

elite -down-> periphery : A. EXCLUSION
periphery -down-> violence : B. MILITARIZATION
violence -down-> crisis : C. DISPLACEMENT
periphery -up-> elite : D. RESISTANCE
violence -up-> elite : E. FRACTURED STATE

@enduml
"""

print("Generating colorful diagram...")
result = gen.generate_from_plantuml(beautiful_plantuml, "sudan_colorful.png")

if result:
    print(f"✅ Generated: {result}")
else:
    print("❌ Failed")
