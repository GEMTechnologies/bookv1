# 🚀 Intelligent Web Generation - Quick Reference

## One-Minute Summary

**What It Does**: Converts your book chapters into beautiful, responsive web pages. The system automatically analyzes each section and applies the most appropriate design template.

**Output**: Single, self-contained HTML file with:
- Responsive design (mobile/tablet/desktop)
- Intelligent section coloring based on content
- Interactive navigation with smooth scrolling
- Professional appearance with no external dependencies

**Try It**: 
```bash
cd /home/gemtech/Desktop/map/books
python demo_web_generation.py
# Output: output/web/Integrated_Business__Technology_Solutions_web.html
```

---

## API Reference

### Main Class: IntelligentWebGenerator

```python
from src.intelligent_web_generator import IntelligentWebGenerator

# Create generator
web_gen = IntelligentWebGenerator()

# Generate HTML
html = web_gen.generate_from_chapters(
    title="Book Title",
    author="Author Name",
    chapter_analyses=chapter_design_maps  # From formatter
)

# Save to file
with open('output.html', 'w') as f:
    f.write(html)
```

### Integration with Formatter

```python
from src.intelligent_book_formatter import IntelligentBookFormatter
from src.intelligent_web_generator import IntelligentWebGenerator

# Step 1: Create formatter
formatter = IntelligentBookFormatter(
    metadata={'title': 'Book', 'author': 'Author'},
    auto_select_design=True
)

# Step 2: Enable section design analysis
formatter.enable_section_designs(True)

# Step 3: Add chapters (automatically analyzed)
formatter.add_chapter({
    'title': 'Chapter 1',
    'sections': [
        {'title': 'Section A', 'content': '...'},
        {'title': 'Section B', 'content': '...'}
    ]
})

# Step 4: Generate web page using formatter's analysis
web_gen = IntelligentWebGenerator()
html = web_gen.generate_from_chapters(
    title='Book',
    author='Author',
    chapter_analyses=formatter.chapter_design_maps
)

# Step 5: Save
with open('book.html', 'w') as f:
    f.write(html)
```

---

## Features

### Design Intelligence
- **Automatic Analysis**: System analyzes section content
- **Smart Assignment**: Assigns design based on content type
  - Business content → Corporate Blue (#003366)
  - Technical content → Modern Bold (#1a3a52)
  - Creative content → Creative Colorful (#2c3e50)
  - Academic content → Dark Gray (#2c2c2c)
- **Visual Distinction**: Each design has unique colors and styling
- **Section Badges**: Shows which design was selected and why

### Responsive Design
- **Desktop** (1200px+): Full layout with sidebar
- **Tablet** (768px-1024px): Adjusted spacing
- **Mobile** (<768px): Stacked layout, optimized fonts

### Interactive Features
- Sticky sidebar navigation
- Smooth scroll-to-section on link click
- Automatic section highlighting as you scroll
- Table of contents with section links
- Dark mode support (CSS media query)

### No Dependencies
- Pure HTML, CSS, JavaScript
- No external libraries required
- Single file output
- Works offline
- Fast loading

---

## Section Design Classes

The HTML uses design classes for styling:

```html
<div class="section academic">...</div>
<div class="section business">...</div>
<div class="section technical">...</div>
<div class="section creative">...</div>
```

### CSS Styling
```css
.section.academic { border-left-color: #2c2c2c; }
.section.business { border-left-color: #003366; }
.section.technical { border-left-color: #1a3a52; }
.section.creative { border-left-color: #2c3e50; }
```

Each design includes:
- Colored left border
- Gradient background
- Colored headings
- Consistent typography

---

## Output Structure

### Generated HTML Contains

1. **Header** - Title, author, metadata
2. **Sidebar Navigation** - Table of contents with chapter/section links
3. **Main Content** - Chapter and section HTML
4. **CSS** - Complete styling, responsive, dark mode
5. **JavaScript** - Navigation, smooth scroll, highlighting

### File Size
- ~17KB for 3 chapters, 9 sections
- ~1.8KB per section average
- Fully self-contained, no external files

---

## Customization

### Change Design Templates
Edit `src/design_templates.py` to modify color schemes:

```python
class ModernBoldTemplate(DesignTemplate):
    color_scheme = {
        'primary': '#1a3a52',  # Change this
        'secondary': '#ff9900',
        'text': '#000',
        'background': '#fff'
    }
```

### Customize Output Directory
```python
web_gen = IntelligentWebGenerator(output_dir='custom/path')
```

### Add Custom Sections
```python
chapters_data = {
    'chapters': [
        {
            'title': 'Chapter 1',
            'sections': [
                {
                    'title': 'Section A',
                    'content': 'Content here',
                    'design_name': 'Corporate Blue',
                    'content_type': 'business'
                }
            ]
        }
    ]
}
```

---

## Troubleshooting

### HTML file not created
```python
# Check output directory exists
import os
os.makedirs('output/web', exist_ok=True)

# Check formatter has chapters
print(len(formatter.chapter_design_maps))  # Should > 0

# Check web_gen.generate_from_chapters() returns HTML
html = web_gen.generate_from_chapters(...)
print(len(html))  # Should be > 10000
```

### Sections not styled correctly
```python
# Verify formatter analyzed sections
for chapter in formatter.chapter_design_maps:
    print(chapter)  # Should show design assignments

# Check output HTML contains classes
with open('output.html', 'r') as f:
    content = f.read()
    if 'class="section' in content:
        print("✓ Section classes found")
```

### Responsive design not working
- Check CSS media queries are in output HTML
- Test on actual mobile device (browser mobile view may not trigger all CSS)
- Check browser supports CSS media queries (all modern browsers do)

---

## Performance Tips

1. **Reduce Chapters**
   - Fewer sections = smaller file
   - Demo has 9 sections = 17KB

2. **Lazy Load Images**
   - If adding images, use `<img loading="lazy">`
   - Saves bandwidth on initial load

3. **Cache in Browser**
   - Single HTML file = easy caching
   - Add `cache-control` headers if serving via web server

4. **Minify Output** (Optional)
   - Use minifier on CSS/JS in generated HTML
   - Can reduce file size by 20-30%

---

## Examples

### Example 1: Simple Two-Chapter Book
```python
formatter = IntelligentBookFormatter(
    metadata={'title': 'Quick Book'},
    auto_select_design=True
)
formatter.enable_section_designs(True)

# Chapter 1: Business
formatter.add_chapter({
    'title': 'Business Basics',
    'sections': [
        {'title': 'Overview', 'content': 'Market analysis and strategy...'},
        {'title': 'Execution', 'content': 'Implementation details...'}
    ]
})

# Chapter 2: Technical
formatter.add_chapter({
    'title': 'Technical Details',
    'sections': [
        {'title': 'Architecture', 'content': 'System design...'},
        {'title': 'Deployment', 'content': 'Production setup...'}
    ]
})

# Generate
web_gen = IntelligentWebGenerator()
html = web_gen.generate_from_chapters(
    'Quick Book', 'Author',
    chapter_analyses=formatter.chapter_design_maps
)

with open('book.html', 'w') as f:
    f.write(html)
```

### Example 2: Direct HTML Generation
```python
from src.web_page_generator import WebPageGenerator

# If you don't want design intelligence
gen = WebPageGenerator()
html = gen.generate_page(
    title='Simple Book',
    chapters=[
        {
            'title': 'Chapter 1',
            'sections': [
                {'title': 'Section A', 'content': 'Text...'},
                {'title': 'Section B', 'content': 'Text...'}
            ]
        }
    ]
)

with open('simple.html', 'w') as f:
    f.write(html)
```

---

## File Locations

| File | Purpose |
|------|---------|
| `src/web_page_generator.py` | Basic web generation |
| `src/intelligent_web_generator.py` | Design-aware generation |
| `src/design_templates.py` | Color schemes (4 templates) |
| `src/design_selector.py` | Design selection logic |
| `src/section_design_intelligence.py` | Content analysis |
| `demo_web_generation.py` | Working example |
| `output/web/` | Generated HTML files |

---

## Key Methods

### IntelligentWebGenerator

```python
# Main entry point
generate_from_chapters(title, author, chapter_analyses)

# Helpers
_build_chapters_data(chapter_analyses)      # Convert analyses
_generate_intelligent_css(chapters_data)    # Generate CSS
_generate_interactive_js()                  # Generate JavaScript
_generate_toc(chapters_data)                # Generate TOC
_generate_content(chapters_data)            # Generate content HTML
```

### WebPageGenerator

```python
# Main entry point
generate_page(title, chapters, author='', output_dir='output')

# Helpers
_build_html_structure()       # Complete HTML
_generate_base_css()          # Responsive CSS
_generate_navigation_js()     # Interactive JS
_generate_sidebar_navigation() # Sidebar TOC
_generate_chapters_html()     # Chapter content
```

---

## CSS Classes Used

```css
.header              /* Page header */
.main-container      /* Main content wrapper */
.sidebar-nav         /* Sidebar navigation */
.content             /* Main content area */
.chapter             /* Chapter wrapper */
.section             /* Section wrapper */
.section.academic    /* Academic section styling */
.section.business    /* Business section styling */
.section.technical   /* Technical section styling */
.section.creative    /* Creative section styling */
.toc-link            /* TOC link styling */
.active-section      /* Currently highlighted section */
```

---

## Browser Support

- ✅ Chrome 90+
- ✅ Firefox 88+
- ✅ Safari 14+
- ✅ Edge 90+
- ✅ Mobile browsers (iOS Safari, Chrome Mobile)

All modern CSS features used (Flexbox, Media Queries, CSS Grid)

---

## See Also

- `WEB_GENERATION_SUMMARY.md` - Full documentation
- `demo_web_generation.py` - Working example
- `src/design_templates.py` - Design customization
- `README.md` - Project overview
