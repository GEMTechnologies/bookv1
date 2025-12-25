# 🎨 Intelligent Section-Level Design System

## Overview

The **Intelligent Section-Level Design System** is an advanced feature that analyzes your document **per chapter, section, and subsection** to apply **different professional designs** to different parts automatically. 

Instead of one design for the entire book, the system becomes **intelligent about context** and selects the most appropriate design template for each section's content type.

---

## 🧠 How It Works

### 1. Content Analysis
When you add a chapter, the system:
- ✅ Extracts all sections (H1, H2, H3)
- ✅ Analyzes section content to identify type
- ✅ Determines formality, creativity, and technical depth

### 2. Intelligent Design Selection
For each section, the system selects:

| Content Type | Selected Design | Characteristics |
|---|---|---|
| **Academic/Scholarly** | Elegant Minimalist | Clean typography, professional book aesthetic |
| **Business/Corporate** | Corporate Blue | Professional colors, business-focused |
| **Technical/Programming** | Corporate Blue or Modern Bold | Precise, structured, modern |
| **Creative/Narrative** | Creative Colorful | Vibrant colors, engaging layout |
| **General/Mixed** | Modern Bold | Contemporary professional design |

### 3. Styling Generation
The system generates CSS that:
- 🎨 Applies section-specific border colors
- 📝 Sets header colors matching design template
- 🎯 Maintains visual consistency within design family
- 📊 Creates unique visual hierarchy

---

## 💻 API Usage

### Basic Usage - Auto Selection

```python
from src.intelligent_book_formatter import IntelligentBookFormatter, BookMetadata, ChapterContent

# Create formatter with section-level design enabled (default)
metadata = BookMetadata(
    title="Multi-Design Document",
    author="Your Name"
)

formatter = IntelligentBookFormatter(
    metadata=metadata,
    section_designs_enabled=True  # Default: True
)

# Add chapter - system automatically analyzes sections
chapter = ChapterContent(
    number=1,
    title="Mixed Content Chapter",
    content="""
# Chapter Title

## Business Overview
Corporate strategy and market analysis content here...

## Technical Architecture
Programming and system design content here...

## Creative Vision
Imaginative and innovative content here...
"""
)

formatter.add_chapter(chapter)

# Get design summary
summary = formatter.get_section_design_summary(chapter.number)
print(summary)

# Generate PDF with section-level designs
formatter.generate_pdf("multi_design_document.pdf")
```

### Manual Control

```python
# Disable section-level designs (use chapter-level design only)
formatter.enable_section_designs(False)

# Get available designs
designs = formatter.list_available_designs()
for design in designs:
    print(f"{design['name']}: {design['description']}")

# Analyze specific chapter sections before generating
analysis = formatter.analyze_chapter_sections(chapter)
print(f"Found {analysis['analyzed_sections']} sections")
print(f"Design distribution: {analysis['design_distribution']}")
```

### Advanced - Direct Section Analysis

```python
from src.section_design_intelligence import section_analyzer, multi_design_formatter

# Analyze chapter content
chapter_content = "# Your chapter markdown content..."

analysis = multi_design_formatter.process_chapter(
    chapter_content=chapter_content,
    chapter_title="Chapter Title"
)

# Get design assignment for each section
for design_info in analysis['section_designs']:
    print(f"Section: {design_info['section_title']}")
    print(f"Template: {design_info['template'].name}")
    print(f"Reasoning: {design_info['reasoning']}")
    print(f"Colors: {design_info['template'].color_scheme}")
```

---

## 📊 System Components

### 1. **SectionAnalyzer** (`section_design_intelligence.py`)
- Extracts sections from markdown
- Analyzes content characteristics
- Assigns design to each section

### 2. **SectionStyleInjector** (`section_design_intelligence.py`)
- Generates section-specific CSS
- Wraps sections with design classes
- Applies color schemes and typography

### 3. **MultiDesignFormatter** (`section_design_intelligence.py`)
- Orchestrates section analysis
- Generates design summaries
- Produces design statistics

### 4. **Enhanced IntelligentBookFormatter** (`intelligent_book_formatter.py`)
- Integrates section analysis into main formatter
- Caches section design maps
- Provides control methods

---

## 🎨 Design Template Details

### Modern Bold
```
Primary Color: #1a3a52 (Deep Blue)
Secondary: #2c5f8d
Accent: #ff9900 (Orange)
Typography: Arial, sans-serif
Features: Gradients, rounded corners, modern aesthetic
Best For: Contemporary, forward-thinking content
```

### Elegant Minimalist
```
Primary Color: #2c2c2c (Dark Gray)
Accent: #ff9900 (Orange)
Typography: Georgia, serif
Features: Clean lines, minimal borders, professional book feel
Best For: Academic, scholarly, textbook content
```

### Corporate Blue
```
Primary Color: #003366 (Navy Blue)
Secondary: #0066cc
Accent: #ff9900 (Orange)
Typography: Calibri, Arial, sans-serif
Features: Professional corporate styling, straight lines
Best For: Business, management, professional documents
```

### Creative Colorful
```
Primary Color: #2c3e50
Accent Colors: #e74c3c (Red), #3498db (Blue), #2ecc71 (Green)
Typography: Segoe UI, Arial, sans-serif
Features: Vibrant colors, gradients, circular elements
Best For: Creative, illustrated, engaging content
```

---

## 📈 Example: Real-World Multi-Design Document

Given this chapter:

```markdown
# Technology and Strategy Guide

## Business Strategy
Corporate initiatives and market analysis...

## System Architecture
Technical implementation details...

## Innovative Solutions
Creative approaches and unique vision...
```

The system produces:

```
📚 Chapter: Technology and Strategy Guide
   Total Sections: 3

🎨 Design Distribution:
   • Corporate Blue: 1 section (Business Strategy)
   • Modern Bold: 1 section (System Architecture)
   • Creative Colorful: 1 section (Innovative Solutions)

📋 Section Styles:
   1. Business Strategy
      - Header Color: #003366
      - Border: 4px navy blue
      - Font: Calibri, professional
   
   2. System Architecture
      - Header Color: #1a3a52
      - Border: 4px deep blue
      - Font: Arial, modern
   
   3. Innovative Solutions
      - Header Color: #2c3e50
      - Border: 4px dark slate
      - Font: Segoe UI, vibrant colors
```

---

## 🚀 Advanced Features

### Content Type Detection
Analyzes keywords to identify:
- Academic: "research", "methodology", "analysis", "scholarly"
- Business: "business", "corporate", "strategy", "management"
- Technical: "programming", "algorithm", "system", "code"
- Creative: "story", "fiction", "creative", "imagination"

### Tone Analysis
Evaluates:
- **Formality Level** - Academic vs. casual language
- **Creativity** - Imaginative vs. technical language
- **Technical Depth** - Specialized terminology

### Visual Consistency
- Designs within same family maintain consistency
- Color gradients create visual flow
- Typography hierarchy reinforces content structure

---

## 🎯 Best Practices

1. **Natural Content Organization**
   - Organize related content in sections
   - Use clear H2/H3 headings
   - Keep sections focused on single topic

2. **Mixed Content Books**
   - Combine business + technical chapters
   - Mix academic + creative sections
   - System handles design transitions smoothly

3. **Customization**
   - Disable section designs for uniform look
   - Manual design selection per chapter
   - Combine with chapter-level design choice

4. **Testing**
   - Review section analysis summaries
   - Adjust content if designs don't match intent
   - Export to PDF to verify styling

---

## 📋 Command Reference

```python
# Enable/disable section designs
formatter.enable_section_designs(True)   # Enable intelligent section design
formatter.enable_section_designs(False)  # Use uniform design

# Analyze specific chapter
analysis = formatter.analyze_chapter_sections(chapter)

# Get summary
summary = formatter.get_section_design_summary(chapter_number)
print(summary)

# Set design preference
formatter.set_design('corporate_blue')

# List available designs
designs = formatter.list_available_designs()
```

---

## 🔧 Troubleshooting

| Issue | Solution |
|---|---|
| Design not changing per section | Ensure section headings (##) are present |
| Wrong design selected | Content keywords may not match expected type - review section content |
| All sections same design | May need more varied content types in chapter |
| CSS not applying | Verify formatter.enable_section_designs(True) |

---

## 📊 Design Selection Logic

```
Content Analysis → Content Type Detection → Design Selection
     ↓                    ↓                        ↓
 Keywords         Formality + Creativity    Template Assignment
 Language         Technical Depth           Color Scheme
 Structure        Tone Analysis             Typography
```

---

## 🎓 Learning More

- **Design Templates**: See `design_templates.py` for template definitions
- **Selector Logic**: See `design_selector.py` for content analysis
- **Section Intelligence**: See `section_design_intelligence.py` for core logic
- **Integration**: See `intelligent_book_formatter.py` for formatter integration

---

## ✨ Key Advantages

✅ **Automatic** - No manual design selection needed
✅ **Intelligent** - Content-aware design matching
✅ **Professional** - All designs are production-quality
✅ **Flexible** - Can be disabled or manually overridden
✅ **Unique** - Every section gets contextually appropriate styling
✅ **Visual Hierarchy** - Design changes guide reader through document
✅ **Scalable** - Works with any number of chapters/sections
✅ **Integrated** - Built into existing book formatter

---

## 🎨 Visual Example

Same content with different section designs:

```
┌─────────────────────────────────┐
│   Business Strategy             │  ← Corporate Blue (#003366)
│   Navy headers, professional    │
├─────────────────────────────────┤
│   Technical Architecture        │  ← Modern Bold (#1a3a52)
│   Deep blue headers, gradients  │
├─────────────────────────────────┤
│   Creative Solutions            │  ← Creative Colorful (#2c3e50)
│   Vibrant colors, engaging      │
└─────────────────────────────────┘
```

Each section automatically selects the best visual presentation for its content!

---

**The system makes your documents intelligent about content and creates truly unique, professionally designed multi-design documents automatically.** 🚀
