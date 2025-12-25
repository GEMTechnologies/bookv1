# PlantUML Styling Guide - Colors, 3D Effects & Beautiful Diagrams

## Yes! PlantUML supports extensive styling:

✅ **Colors** (solid, gradients)  
✅ **3D Effects** (shadows, depth)  
✅ **Rounded corners**  
✅ **Custom fonts & sizes**  
✅ **Thick/thin arrows**  
✅ **Dashed/dotted lines**  
✅ **Background colors**  
✅ **Themes** (professional, modern, etc.)

## Basic Styling Options

### 1. Enable 3D Shadows
```plantuml
skinparam shadowing true
```

### 2. Rounded Corners
```plantuml
skinparam roundcorner 15
```

### 3. Background Color
```plantuml
skinparam backgroundColor #f5f7fa
```

### 4. Rectangle Colors

**Solid Colors:**
```plantuml
rectangle "Elite Core" as elite #e74c3c
rectangle "Periphery" as periphery #f39c12
```

**Gradient Colors (some PlantUML versions):**
```plantuml
rectangle "Component" #startColor-#endColor
```

### 5. Custom Styling with skinparam

```plantuml
skinparam rectangle {
    BackgroundColor #3498db
    BorderColor #2c3e50
    BorderThickness 3
    FontColor white
    FontSize 14
    FontStyle bold
}
```

### 6. Arrow Styling

**Colored Arrows:**
```plantuml
A -[#e74c3c]-> B
```

**Thick Arrows:**
```plantuml
A -[thickness=4]-> B
```

**Dashed Arrows:**
```plantuml
A -[dashed]-> B
```

**Combined:**
```plantuml
A -[#e74c3c,dashed,thickness=3]-> B : Label
```

## Professional Color Schemes

### Academic Blue
```plantuml
#2c3e50  ' Dark blue-gray (borders)
#3498db  ' Bright blue (primary)  
#5dade2  ' Light blue (secondary)
#ecf0f1  ' Light gray (background)
```

### Conflict Analysis (Reds/Oranges)
```plantuml
#e74c3c  ' Red (crisis)
#f39c12  ' Orange (warning)
#9b59b6  ' Purple (violence)
#c0392b  ' Dark red (severe)
```

### Professional Green
```plantuml
#27ae60  ' Green (positive)
#16a085  ' Teal (neutral)
#2ecc71  ' Light green (growth)
#1abc9c  ' Turquoise (info)
```

## Complete Example - Beautiful Sudan Framework

```plantuml
@startuml

' 3D effects and styling
skinparam shadowing true
skinparam backgroundColor white
skinparam roundcorner 15

' Rectangle styling
skinparam rectangle {
    BorderColor #2c3e50
    BorderThickness 3
    FontColor white
    FontSize 13
    FontStyle bold
}

' Arrow styling
skinparam arrow {
    Color #34495e
    Thickness 3
}

' Colored components
rectangle "THE ELITE CORE\\n(Khartoum)" as elite #e74c3c
rectangle "THE PERIPHERY\\n(Regions)" as periphery #f39c12
rectangle "VIOLENCE" as violence #9b59b6
rectangle "CRISIS" as crisis #c0392b

' Connections
elite -down-> periphery : A. EXCLUSION
periphery -down-> violence : B. MILITARIZATION
violence -down-> crisis : C. DISPLACEMENT

' Feedback (dashed for distinction)
periphery -[dashed]up-> elite : D. RESISTANCE
violence -[dashed]up-> elite : E. FRACTURE

@enduml
```

## Pre-Built Themes

PlantUML has built-in themes:

```plantuml
!theme cerulean
!theme bluegray
!theme plain
!theme sketchy
!theme vibrant
```

## Tips for Best Visual Results

1. **Use contrasting colors** - Dark text on light backgrounds
2. **Consistent color scheme** - 3-5 colors max
3. **Shadows add depth** - Enable `shadowing true`
4. **Round corners** look modern - Use `roundcorner 15-20`
5. **Thick borders** for emphasis - `BorderThickness 3`
6. **Dashed lines** for feedback loops
7. **White text** on dark backgrounds for readability

## Color Resources

- HTML Color Names: https://htmlcolorcodes.com/
- Professional Palettes: https://colorhunt.co/
- Academic Colors: Blues, Grays, Teals
- Conflict Colors: Reds, Oranges, Purples

Your diagrams can be as beautiful as any professional infographic! 🎨
