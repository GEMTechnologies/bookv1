# PlantUML Usage Guide for Book Generation

## Quick Start - How to Use PlantUML in Your Book

PlantUML is now **fully integrated** and will automatically handle complex diagrams with cycles and feedback loops.

### Method 1: Let the System Auto-Generate (Easiest)

Just use the normal `[DIAGRAM:]` tag in your markdown:

```markdown
[DIAGRAM: Framework showing Sudan conflict structure with THE ELITE CORE at top, 
connected to THE PERIPHERY via exclusion, then INSTRUMENTAL VIOLENCE via militarization, 
ending in HUMANITARIAN CATASTROPHE, with armed resistance and fractured state feedback loops]
```

The system will detect it's complex and use PlantUML automatically!

### Method 2: Explicit PlantUML Code (Most Control)

For complex diagrams where you want exact control, embed PlantUML syntax:

```markdown
[PLANTUML:
@startuml
skinparam backgroundColor white
skinparam rectangleFontSize 12

rectangle "THE ELITE CORE\\n(Khartoum-based)" as elite
rectangle "THE PERIPHERY\\n(Darfur, Kordofan, Blue Nile, South)" as periphery
rectangle "INSTRUMENTAL VIOLENCE\\n(RSF vs. SAF)" as violence
rectangle "HUMANITARIAN CATASTROPHE" as crisis

elite -down-> periphery : A. EXCLUSION
periphery -down-> violence : B. MILITARIZATION  
violence -down-> crisis : C. DISPLACEMENT
periphery -up-> elite : D. ARMED RESISTANCE
violence -up-> elite : E. FRACTURED STATE
@enduml
]
```

## PlantUML Syntax Quick Reference

### Basic Shapes

```plantuml
rectangle "Box Text" as alias
actor "Person" as person
database "Data" as db
cloud "Service" as service
```

### Connections

```plantuml
box1 --> box2          # Simple arrow
box1 -down-> box2      # Arrow going down
box1 -up-> box3        # Arrow going up (feedback loop!)
box1 --> box2 : Label  # Labeled arrow
```

### Directions
- `-down->` or `-->` (default)
- `-up->` (for feedback loops)
- `-left->` or `<--`
- `-right->`

### Styling

```plantuml
skinparam backgroundColor white
skinparam rectangleFontSize 12
skinparam rectangleBorderColor #1e40af
skinparam rectangleBackgroundColor #dbeafe
skinparam arrowColor #1e40af
```

## Example: Your Sudan Framework

```plantuml
@startuml
skinparam backgroundColor white
skinparam defaultFontName Arial
skinparam rectangleFontSize 12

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
```

## Cost Comparison

| Method | Cost per Diagram | For 100 Diagrams |
|--------|------------------|------------------|
| **PlantUML** | $0.00 | **$0.00** ✅ |
| Python/Matplotlib | $0.00 | $0.00 ✅ |
| DALL-E | $0.04 | $4.00 |
| Replicate | $0.02-0.10 | $2-10 |

## Tips for Best Results

1. **Use clear box names** - Keep text concise
2. **Label your arrows** - Makes relationships clear
3. **Use `\\n`** for line breaks in text
4. **Directions matter** - Use `-up->` for feedback loops
5. **Test complex diagrams** - Run `test_plantuml_sudan.py` to test

## More Examples

Full PlantUML documentation: https://plantuml.com/
