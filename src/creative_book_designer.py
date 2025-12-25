"""
Creative Book Designer
======================
Creates publication-quality book layouts with:
- Multiple page design templates
- Decorative elements (big numbers, sidebars, callouts)
- Clean content (no markdown artifacts)
- Varied layouts per section
- Professional typography and colors

Inspired by professional book designs:
- Gratitude journals with decorative numbers
- Educational books with callout boxes
- Modern business books with sidebars
- Academic texts with proper hierarchy
"""

import os
import re
from pathlib import Path
from typing import Optional, Dict, List, Any, Tuple
from dataclasses import dataclass, field
from datetime import datetime
import random

try:
    from weasyprint import HTML, CSS
    from weasyprint.text.fonts import FontConfiguration
    HAS_WEASYPRINT = True
except ImportError:
    HAS_WEASYPRINT = False
    print("⚠️ WeasyPrint not installed. Run: pip install weasyprint")


@dataclass
class BookStyle:
    """Book design style configuration"""
    name: str = "Modern Academic"
    
    # Primary palette
    primary: str = "#1a472a"       # Deep green
    secondary: str = "#2d5a3d"     # Medium green  
    accent: str = "#c9a227"        # Gold
    text: str = "#2d3436"          # Dark gray
    light_bg: str = "#f8f9fa"      # Light background
    white: str = "#ffffff"
    
    # Typography
    heading_font: str = "Georgia, 'Times New Roman', serif"
    body_font: str = "'Palatino Linotype', Palatino, Georgia, serif"
    accent_font: str = "'Helvetica Neue', Arial, sans-serif"
    
    # Decorative
    use_big_numbers: bool = True
    use_sidebars: bool = True
    use_callouts: bool = True
    use_pull_quotes: bool = True
    chapter_style: str = "decorative"  # decorative, minimal, bold


# Pre-defined book styles
BOOK_STYLES = {
    "academic_green": BookStyle(
        name="Academic Green",
        primary="#1a472a",
        secondary="#2d5a3d", 
        accent="#c9a227",
    ),
    "professional_blue": BookStyle(
        name="Professional Blue",
        primary="#1a365d",
        secondary="#2c5282",
        accent="#ed8936",
    ),
    "elegant_purple": BookStyle(
        name="Elegant Purple",
        primary="#44337a",
        secondary="#6b46c1",
        accent="#d69e2e",
    ),
    "modern_teal": BookStyle(
        name="Modern Teal",
        primary="#0d4f4f",
        secondary="#0f766e",
        accent="#f59e0b",
    ),
    "classic_burgundy": BookStyle(
        name="Classic Burgundy",
        primary="#7c2d2d",
        secondary="#9c4040",
        accent="#d4a54a",
    ),
}


class ContentCleaner:
    """Clean markdown artifacts and fix formatting issues"""
    
    @staticmethod
    def clean(content: str) -> str:
        """Remove all markdown artifacts and clean content"""
        
        # Remove horizontal rules
        content = re.sub(r'^-{3,}$', '', content, flags=re.MULTILINE)
        content = re.sub(r'^\*{3,}$', '', content, flags=re.MULTILINE)
        content = re.sub(r'^_{3,}$', '', content, flags=re.MULTILINE)
        
        # Remove markdown bold/italic markers but keep text
        content = re.sub(r'\*\*\*(.+?)\*\*\*', r'\1', content)  # ***text***
        content = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', content)  # **text**
        content = re.sub(r'(?<!\*)\*([^*]+)\*(?!\*)', r'<em>\1</em>', content)  # *text*
        content = re.sub(r'__(.+?)__', r'<strong>\1</strong>', content)  # __text__
        content = re.sub(r'(?<!_)_([^_]+)_(?!_)', r'<em>\1</em>', content)  # _text_
        
        # Remove stray asterisks
        content = re.sub(r'(?<!\*)\*(?!\*)', '', content)
        
        # Fix duplicate headings (remove "Section X.X:" prefix if heading follows)
        content = re.sub(r'Section\s+(\d+\.\d+):?\s*\n+(\d+\.\d+\s+)', r'\2', content)
        
        # Remove "Table X.X" duplicates
        content = re.sub(r'(Table\s+\d+\.\d+:?[^\n]*)\n+Table\s+\d+\.\d+\s*\n', r'\1\n', content)
        
        # Clean up excessive newlines
        content = re.sub(r'\n{4,}', '\n\n\n', content)
        
        # Remove markdown code blocks markers
        content = re.sub(r'```\w*\n?', '', content)
        
        # Clean up list markers at start if malformed
        content = re.sub(r'^\s*[-*+]\s*$', '', content, flags=re.MULTILINE)
        
        return content.strip()
    
    @staticmethod
    def extract_sections(content: str) -> List[Dict[str, Any]]:
        """Extract sections with hierarchy"""
        sections = []
        
        # Split by major headings (# or ##)
        parts = re.split(r'^(#{1,2}\s+.+)$', content, flags=re.MULTILINE)
        
        current_section = None
        
        for part in parts:
            part = part.strip()
            if not part:
                continue
            
            # Check if heading
            heading_match = re.match(r'^(#{1,2})\s+(.+)$', part)
            if heading_match:
                if current_section:
                    sections.append(current_section)
                
                level = len(heading_match.group(1))
                title = heading_match.group(2).strip()
                
                # Extract section number if present
                num_match = re.match(r'^(\d+(?:\.\d+)?)\s*[:\-]?\s*(.+)$', title)
                if num_match:
                    section_num = num_match.group(1)
                    title = num_match.group(2)
                else:
                    section_num = ""
                
                current_section = {
                    "level": level,
                    "number": section_num,
                    "title": title,
                    "content": "",
                    "subsections": [],
                    "tables": [],
                    "images": [],
                    "callouts": [],
                }
            elif current_section:
                current_section["content"] += part + "\n"
        
        if current_section:
            sections.append(current_section)
        
        return sections


class CreativeBookDesigner:
    """
    Create publication-quality book layouts with varied designs.
    """
    
    def __init__(
        self,
        style: str = "academic_green",
        custom_style: Optional[BookStyle] = None,
    ):
        self.style = custom_style or BOOK_STYLES.get(style, BOOK_STYLES["academic_green"])
        self.cleaner = ContentCleaner()
        
        # Layout templates for variety
        self.layout_templates = [
            "standard",
            "sidebar_left",
            "sidebar_right",
            "big_number",
            "pullquote",
            "callout_box",
        ]
        
    def design_book(
        self,
        content: str,
        title: str,
        author: str = "",
        output_path: Optional[str] = None,
    ) -> str:
        """
        Design a beautiful book from markdown content.
        
        Args:
            content: Markdown content
            title: Book title
            author: Author name
            output_path: Output PDF path
            
        Returns:
            Path to generated PDF
        """
        print(f"\n{'='*60}")
        print(f"📚 CREATIVE BOOK DESIGNER")
        print(f"{'='*60}")
        print(f"📖 Title: {title}")
        print(f"🎨 Style: {self.style.name}")
        print(f"{'='*60}\n")
        
        # Step 1: Clean content
        print("🧹 Step 1: Cleaning content...")
        clean_content = self.cleaner.clean(content)
        
        # Step 2: Extract sections
        print("📑 Step 2: Extracting sections...")
        sections = self.cleaner.extract_sections(clean_content)
        print(f"   Found {len(sections)} sections")
        
        # Step 3: Generate HTML with varied layouts
        print("🎨 Step 3: Designing pages with varied layouts...")
        html = self._generate_html(title, author, sections)
        
        # Step 4: Generate PDF
        if output_path is None:
            output_path = f"output/{title.replace(' ', '_')}_designed.pdf"
        
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        print(f"📄 Step 4: Generating PDF...")
        self._html_to_pdf(html, output_path)
        
        # Also save HTML
        html_path = output_path.with_suffix('.html')
        with open(html_path, 'w', encoding='utf-8') as f:
            f.write(html)
        
        size_mb = output_path.stat().st_size / (1024 * 1024)
        print(f"\n{'='*60}")
        print(f"✅ BOOK DESIGN COMPLETE!")
        print(f"{'='*60}")
        print(f"📕 PDF: {output_path}")
        print(f"📊 Size: {size_mb:.2f} MB")
        print(f"{'='*60}\n")
        
        return str(output_path)
    
    def _generate_html(self, title: str, author: str, sections: List[Dict]) -> str:
        """Generate beautiful HTML with varied layouts"""
        
        s = self.style  # Shorthand
        
        # Build CSS
        css = self._get_css()
        
        # Build content HTML
        content_html = []
        
        # Title page
        content_html.append(self._render_title_page(title, author))
        
        # Table of contents
        content_html.append(self._render_toc(sections))
        
        # Sections with varied layouts
        for i, section in enumerate(sections):
            layout = self._choose_layout(i, section)
            content_html.append(self._render_section(section, layout, i + 1))
        
        # Combine
        html = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>{title}</title>
    <style>
{css}
    </style>
</head>
<body>
{"".join(content_html)}
</body>
</html>'''
        
        return html
    
    def _get_css(self) -> str:
        """Generate comprehensive CSS"""
        s = self.style
        
        return f'''
/* ============================================
   PAGE SETUP
   ============================================ */
@page {{
    size: A4;
    margin: 2cm 2.5cm 2cm 2.5cm;
    
    @bottom-center {{
        content: counter(page);
        font-family: {s.accent_font};
        font-size: 10pt;
        color: {s.secondary};
    }}
}}

@page:first {{
    @bottom-center {{ content: none; }}
}}

@page title {{
    margin: 0;
    @bottom-center {{ content: none; }}
}}

@page toc {{
    @bottom-center {{ content: counter(page, lower-roman); }}
}}

@page chapter-start {{
    @bottom-center {{ content: none; }}
}}

/* ============================================
   BASE STYLES
   ============================================ */
* {{
    box-sizing: border-box;
    margin: 0;
    padding: 0;
}}

body {{
    font-family: {s.body_font};
    font-size: 11pt;
    line-height: 1.7;
    color: {s.text};
}}

/* ============================================
   TITLE PAGE
   ============================================ */
.title-page {{
    page: title;
    page-break-after: always;
    height: 100vh;
    background: {s.primary};
    color: white;
    padding: 0;
    display: block;
    position: relative;
}}

.title-page-inner {{
    padding: 4cm 3cm;
    text-align: center;
}}

.title-decoration {{
    width: 100px;
    height: 4px;
    background: {s.accent};
    margin: 2cm auto;
}}

.title-page h1 {{
    font-family: {s.heading_font};
    font-size: 36pt;
    font-weight: normal;
    letter-spacing: 1px;
    margin-top: 3cm;
    line-height: 1.2;
}}

.title-page .subtitle {{
    font-family: {s.accent_font};
    font-size: 14pt;
    margin-top: 1cm;
    opacity: 0.9;
}}

.title-page .author {{
    font-family: {s.accent_font};
    font-size: 16pt;
    margin-top: 2cm;
    color: {s.accent};
}}

.title-page .year {{
    position: absolute;
    bottom: 3cm;
    left: 0;
    right: 0;
    text-align: center;
    font-family: {s.accent_font};
    font-size: 12pt;
    opacity: 0.7;
}}

/* Decorative corner */
.title-corner {{
    position: absolute;
    width: 150px;
    height: 150px;
    background: {s.accent};
    opacity: 0.3;
}}

.title-corner-tr {{
    top: 0;
    right: 0;
    clip-path: polygon(100% 0, 0 0, 100% 100%);
}}

.title-corner-bl {{
    bottom: 0;
    left: 0;
    clip-path: polygon(0 0, 0 100%, 100% 100%);
}}

/* ============================================
   TABLE OF CONTENTS
   ============================================ */
.toc {{
    page: toc;
    page-break-after: always;
    padding-top: 2cm;
}}

.toc h2 {{
    font-family: {s.heading_font};
    font-size: 24pt;
    color: {s.primary};
    text-align: center;
    margin-bottom: 2cm;
    padding-bottom: 0.5cm;
    border-bottom: 3px solid {s.accent};
}}

.toc-item {{
    display: flex;
    align-items: baseline;
    margin: 0.6em 0;
    font-size: 11pt;
}}

.toc-item.level-1 {{
    font-weight: bold;
    font-size: 12pt;
    margin-top: 1.2em;
    color: {s.primary};
}}

.toc-item.level-2 {{
    padding-left: 1.5em;
}}

.toc-number {{
    color: {s.accent};
    font-family: {s.accent_font};
    font-weight: bold;
    min-width: 2.5em;
}}

.toc-title {{
    flex: 1;
}}

.toc-dots {{
    flex: 1;
    border-bottom: 1px dotted {s.secondary};
    margin: 0 0.5em;
    opacity: 0.4;
}}

/* ============================================
   SECTION LAYOUTS
   ============================================ */

/* --- Standard Section --- */
.section {{
    page-break-before: always;
    padding-top: 1cm;
}}

.section-header {{
    margin-bottom: 1.5cm;
    position: relative;
}}

.section-number {{
    font-family: {s.accent_font};
    font-size: 14pt;
    color: {s.accent};
    text-transform: uppercase;
    letter-spacing: 3px;
    margin-bottom: 0.5cm;
}}

.section-title {{
    font-family: {s.heading_font};
    font-size: 26pt;
    color: {s.primary};
    line-height: 1.2;
    padding-bottom: 0.5cm;
    border-bottom: 3px solid {s.accent};
}}

/* --- Big Number Layout --- */
.section.big-number .section-header {{
    display: flex;
    align-items: flex-start;
    gap: 1cm;
}}

.big-num {{
    font-family: {s.heading_font};
    font-size: 120pt;
    line-height: 0.8;
    color: {s.primary};
    opacity: 0.15;
    position: absolute;
    top: -0.5cm;
    left: -0.5cm;
}}

.section.big-number .section-title {{
    position: relative;
    z-index: 1;
    border-bottom: none;
    padding-left: 0.5cm;
    border-left: 4px solid {s.accent};
}}

/* --- Sidebar Layout --- */
.sidebar-layout {{
    display: grid;
    grid-template-columns: 1fr 200px;
    gap: 1.5cm;
}}

.sidebar-layout.left {{
    grid-template-columns: 200px 1fr;
}}

.sidebar-layout .main-content {{
    order: 1;
}}

.sidebar-layout.left .main-content {{
    order: 2;
}}

.sidebar {{
    background: {s.light_bg};
    padding: 1cm;
    border-left: 4px solid {s.accent};
    font-size: 10pt;
}}

.sidebar-layout.left .sidebar {{
    border-left: none;
    border-right: 4px solid {s.accent};
}}

.sidebar-title {{
    font-family: {s.accent_font};
    font-size: 10pt;
    font-weight: bold;
    text-transform: uppercase;
    letter-spacing: 1px;
    color: {s.primary};
    margin-bottom: 0.5cm;
}}

/* ============================================
   CONTENT ELEMENTS
   ============================================ */
   
/* Paragraphs */
p {{
    margin-bottom: 0.8em;
    text-align: justify;
    orphans: 3;
    widows: 3;
}}

/* Headings */
h2 {{
    font-family: {s.heading_font};
    font-size: 18pt;
    color: {s.primary};
    margin-top: 1.5em;
    margin-bottom: 0.6em;
    padding-left: 0.5em;
    border-left: 4px solid {s.accent};
    page-break-after: avoid;
}}

h3 {{
    font-family: {s.heading_font};
    font-size: 14pt;
    color: {s.secondary};
    margin-top: 1.2em;
    margin-bottom: 0.5em;
    page-break-after: avoid;
}}

h4 {{
    font-family: {s.accent_font};
    font-size: 12pt;
    color: {s.primary};
    margin-top: 1em;
    margin-bottom: 0.4em;
    page-break-after: avoid;
}}

/* Drop Cap */
.drop-cap::first-letter {{
    font-family: {s.heading_font};
    font-size: 3.5em;
    float: left;
    line-height: 0.8;
    padding-right: 0.1em;
    color: {s.primary};
    font-weight: bold;
}}

/* Pull Quote */
.pull-quote {{
    background: linear-gradient(135deg, {s.primary} 0%, {s.secondary} 100%);
    color: white;
    padding: 1.5cm;
    margin: 1.5cm 0;
    position: relative;
    page-break-inside: avoid;
}}

.pull-quote::before {{
    content: """;
    font-family: Georgia, serif;
    font-size: 80pt;
    position: absolute;
    top: 0;
    left: 0.5cm;
    color: {s.accent};
    opacity: 0.5;
    line-height: 1;
}}

.pull-quote p {{
    font-family: {s.heading_font};
    font-size: 14pt;
    font-style: italic;
    line-height: 1.5;
    text-align: center;
    position: relative;
    z-index: 1;
    margin: 0;
}}

/* Callout Box */
.callout {{
    background: {s.light_bg};
    border: 1px solid {s.secondary};
    border-radius: 8px;
    padding: 1cm;
    margin: 1.5em 0;
    page-break-inside: avoid;
    position: relative;
}}

.callout-icon {{
    position: absolute;
    top: -12px;
    left: 1cm;
    background: {s.accent};
    color: white;
    width: 30px;
    height: 30px;
    border-radius: 50%;
    text-align: center;
    line-height: 30px;
    font-size: 14pt;
}}

.callout-title {{
    font-family: {s.accent_font};
    font-size: 11pt;
    font-weight: bold;
    color: {s.primary};
    margin-bottom: 0.5em;
    text-transform: uppercase;
    letter-spacing: 1px;
}}

.callout-content {{
    font-size: 10pt;
}}

/* Key Points Box */
.key-points {{
    background: {s.primary};
    color: white;
    padding: 1cm;
    margin: 1.5em 0;
    border-radius: 0 8px 8px 0;
    border-left: 5px solid {s.accent};
    page-break-inside: avoid;
}}

.key-points-title {{
    font-family: {s.accent_font};
    font-size: 12pt;
    font-weight: bold;
    margin-bottom: 0.5em;
    color: {s.accent};
}}

.key-points ul {{
    margin: 0;
    padding-left: 1.2em;
}}

.key-points li {{
    margin: 0.3em 0;
}}

/* Tables */
.table-container {{
    margin: 1.5em 0;
    page-break-inside: avoid;
}}

.table-caption {{
    font-family: {s.accent_font};
    font-size: 10pt;
    font-weight: bold;
    color: {s.secondary};
    margin-bottom: 0.5em;
}}

table {{
    width: 100%;
    border-collapse: collapse;
    font-size: 10pt;
}}

thead {{
    background: {s.primary};
    color: white;
}}

th {{
    padding: 10px 12px;
    text-align: left;
    font-family: {s.accent_font};
    font-weight: 600;
}}

td {{
    padding: 10px 12px;
    border-bottom: 1px solid #e2e8f0;
}}

tbody tr:nth-child(even) {{
    background: {s.light_bg};
}}

/* Numbered List */
ol.styled {{
    counter-reset: item;
    list-style: none;
    padding: 0;
}}

ol.styled li {{
    counter-increment: item;
    margin: 1em 0;
    padding-left: 3em;
    position: relative;
}}

ol.styled li::before {{
    content: counter(item);
    position: absolute;
    left: 0;
    top: 0;
    width: 2em;
    height: 2em;
    background: {s.accent};
    color: white;
    border-radius: 50%;
    text-align: center;
    line-height: 2em;
    font-family: {s.accent_font};
    font-weight: bold;
}}

/* Bullet List */
ul.styled {{
    list-style: none;
    padding: 0;
}}

ul.styled li {{
    margin: 0.5em 0;
    padding-left: 1.5em;
    position: relative;
}}

ul.styled li::before {{
    content: "▸";
    position: absolute;
    left: 0;
    color: {s.accent};
    font-weight: bold;
}}

/* Section Divider */
.section-divider {{
    text-align: center;
    margin: 2em 0;
    color: {s.accent};
    font-size: 14pt;
    letter-spacing: 8px;
}}

/* Figure */
.figure {{
    margin: 1.5em 0;
    text-align: center;
    page-break-inside: avoid;
}}

.figure img {{
    max-width: 90%;
    height: auto;
}}

.figure-caption {{
    font-family: {s.accent_font};
    font-size: 9pt;
    color: {s.secondary};
    margin-top: 0.5em;
    font-style: italic;
}}

/* Page Break */
.page-break {{
    page-break-before: always;
}}

/* Chapter End */
.chapter-end {{
    text-align: center;
    margin-top: 3cm;
    padding-top: 1cm;
    border-top: 1px solid {s.secondary};
}}

.chapter-end-ornament {{
    font-size: 24pt;
    color: {s.accent};
    opacity: 0.5;
}}
'''
    
    def _render_title_page(self, title: str, author: str) -> str:
        """Render beautiful title page"""
        year = datetime.now().year
        
        return f'''
<div class="title-page">
    <div class="title-corner title-corner-tr"></div>
    <div class="title-corner title-corner-bl"></div>
    <div class="title-page-inner">
        <div class="title-decoration"></div>
        <h1>{title}</h1>
        <div class="title-decoration"></div>
        {f'<div class="author">{author}</div>' if author else ''}
    </div>
    <div class="year">{year}</div>
</div>
'''
    
    def _render_toc(self, sections: List[Dict]) -> str:
        """Render table of contents"""
        toc_items = []
        
        for section in sections:
            level = section.get("level", 1)
            number = section.get("number", "")
            title = section.get("title", "")
            
            toc_items.append(f'''
<div class="toc-item level-{level}">
    <span class="toc-number">{number}</span>
    <span class="toc-title">{title}</span>
    <span class="toc-dots"></span>
</div>''')
        
        return f'''
<div class="toc">
    <h2>Contents</h2>
    {"".join(toc_items)}
</div>
'''
    
    def _choose_layout(self, index: int, section: Dict) -> str:
        """Choose varied layout for section"""
        # Alternate layouts for visual interest
        layouts = ["standard", "big_number", "standard", "sidebar_right", "standard", "big_number"]
        return layouts[index % len(layouts)]
    
    def _render_section(self, section: Dict, layout: str, index: int) -> str:
        """Render section with specified layout"""
        number = section.get("number", str(index))
        title = section.get("title", f"Section {index}")
        content = section.get("content", "")
        
        # Process content
        processed_content = self._process_content(content, index)
        
        # Choose layout
        if layout == "big_number":
            return self._render_big_number_section(number, title, processed_content)
        elif layout == "sidebar_right":
            return self._render_sidebar_section(number, title, processed_content, "right")
        elif layout == "sidebar_left":
            return self._render_sidebar_section(number, title, processed_content, "left")
        else:
            return self._render_standard_section(number, title, processed_content)
    
    def _render_standard_section(self, number: str, title: str, content: str) -> str:
        """Render standard section layout"""
        return f'''
<div class="section">
    <div class="section-header">
        <div class="section-number">Section {number}</div>
        <h1 class="section-title">{title}</h1>
    </div>
    <div class="section-content">
        {content}
    </div>
    <div class="chapter-end">
        <div class="chapter-end-ornament">◆ ◆ ◆</div>
    </div>
</div>
'''
    
    def _render_big_number_section(self, number: str, title: str, content: str) -> str:
        """Render section with big decorative number"""
        # Extract just the main number for display
        main_num = number.split('.')[0] if '.' in number else number
        
        return f'''
<div class="section big-number">
    <div class="section-header">
        <div class="big-num">{main_num}</div>
        <div>
            <div class="section-number">Section {number}</div>
            <h1 class="section-title">{title}</h1>
        </div>
    </div>
    <div class="section-content">
        {content}
    </div>
    <div class="chapter-end">
        <div class="chapter-end-ornament">◆ ◆ ◆</div>
    </div>
</div>
'''
    
    def _render_sidebar_section(self, number: str, title: str, content: str, side: str) -> str:
        """Render section with sidebar"""
        # Extract key points for sidebar
        key_points = self._extract_key_points(content)
        
        sidebar_class = "left" if side == "left" else ""
        
        return f'''
<div class="section">
    <div class="section-header">
        <div class="section-number">Section {number}</div>
        <h1 class="section-title">{title}</h1>
    </div>
    <div class="sidebar-layout {sidebar_class}">
        <div class="main-content">
            {content}
        </div>
        <div class="sidebar">
            <div class="sidebar-title">Key Points</div>
            {key_points}
        </div>
    </div>
    <div class="chapter-end">
        <div class="chapter-end-ornament">◆ ◆ ◆</div>
    </div>
</div>
'''
    
    def _process_content(self, content: str, section_index: int) -> str:
        """Process content with styling and structure"""
        
        # Split into paragraphs
        paragraphs = content.split('\n\n')
        processed = []
        
        first_para = True
        para_count = 0
        
        for para in paragraphs:
            para = para.strip()
            if not para:
                continue
            
            # Check for headings
            if para.startswith('###'):
                text = para.lstrip('#').strip()
                processed.append(f'<h3>{text}</h3>')
                continue
            elif para.startswith('##'):
                text = para.lstrip('#').strip()
                processed.append(f'<h2>{text}</h2>')
                continue
            
            # Check for tables
            if '|' in para and para.count('|') > 2:
                processed.append(self._process_table(para))
                continue
            
            # Check for lists
            if para.startswith('- ') or para.startswith('* '):
                processed.append(self._process_list(para, 'ul'))
                continue
            
            if re.match(r'^\d+\.\s', para):
                processed.append(self._process_list(para, 'ol'))
                continue
            
            # Regular paragraph
            para_count += 1
            
            # First paragraph gets drop cap
            if first_para and len(para) > 100:
                processed.append(f'<p class="drop-cap">{para}</p>')
                first_para = False
            # Add pull quote occasionally
            elif para_count == 4 and len(para) > 150:
                # Extract a sentence for pull quote
                sentences = re.split(r'(?<=[.!?])\s+', para)
                if len(sentences) > 2:
                    quote = sentences[1] if len(sentences[1]) < 200 else sentences[0]
                    processed.append(f'''
<div class="pull-quote">
    <p>{quote}</p>
</div>''')
                processed.append(f'<p>{para}</p>')
            else:
                processed.append(f'<p>{para}</p>')
        
        return '\n'.join(processed)
    
    def _process_table(self, table_text: str) -> str:
        """Process markdown table to HTML"""
        lines = table_text.strip().split('\n')
        
        html = ['<div class="table-container"><table>']
        
        for i, line in enumerate(lines):
            if '---' in line:
                continue  # Skip separator
            
            cells = [c.strip() for c in line.split('|') if c.strip()]
            
            if i == 0:
                html.append('<thead><tr>')
                for cell in cells:
                    html.append(f'<th>{cell}</th>')
                html.append('</tr></thead><tbody>')
            else:
                html.append('<tr>')
                for cell in cells:
                    html.append(f'<td>{cell}</td>')
                html.append('</tr>')
        
        html.append('</tbody></table></div>')
        
        return '\n'.join(html)
    
    def _process_list(self, list_text: str, list_type: str) -> str:
        """Process markdown list to styled HTML"""
        lines = list_text.strip().split('\n')
        
        html = [f'<{list_type} class="styled">']
        
        for line in lines:
            # Remove list marker
            text = re.sub(r'^[\-\*\d+\.]\s*', '', line.strip())
            if text:
                html.append(f'<li>{text}</li>')
        
        html.append(f'</{list_type}>')
        
        return '\n'.join(html)
    
    def _extract_key_points(self, content: str) -> str:
        """Extract key points for sidebar"""
        # Find sentences with key phrases
        key_phrases = ['important', 'essential', 'key', 'critical', 'fundamental', 
                       'significant', 'crucial', 'primary', 'main', 'central']
        
        sentences = re.split(r'(?<=[.!?])\s+', content)
        key_points = []
        
        for sentence in sentences:
            for phrase in key_phrases:
                if phrase in sentence.lower() and len(sentence) < 200:
                    key_points.append(f'<li>{sentence.strip()}</li>')
                    break
            if len(key_points) >= 3:
                break
        
        if not key_points:
            # Just take first few sentences
            for sentence in sentences[:3]:
                if len(sentence) > 30:
                    key_points.append(f'<li>{sentence.strip()[:150]}...</li>')
        
        return f'<ul class="styled">{"".join(key_points)}</ul>'
    
    def _html_to_pdf(self, html: str, output_path: Path):
        """Convert HTML to PDF"""
        font_config = FontConfiguration()
        doc = HTML(string=html)
        doc.write_pdf(str(output_path), font_config=font_config)


def design_book(
    content: str,
    title: str,
    author: str = "",
    style: str = "academic_green",
    output_path: Optional[str] = None,
) -> str:
    """
    Convenience function to design a beautiful book.
    
    Args:
        content: Markdown content
        title: Book title
        author: Author name  
        style: Style preset (academic_green, professional_blue, elegant_purple, modern_teal, classic_burgundy)
        output_path: Output PDF path
        
    Returns:
        Path to generated PDF
    """
    designer = CreativeBookDesigner(style=style)
    return designer.design_book(content, title, author, output_path)


if __name__ == "__main__":
    # Demo
    sample_content = '''
# 1.0 Introduction to Research

Research is a systematic investigation aimed at discovering new knowledge. This chapter explores the fundamentals of research methodology.

## 1.1 What is Research?

Research can be defined as the systematic process of collecting, analyzing, and interpreting information to increase understanding of a phenomenon. It is essential for advancing knowledge in all fields of study.

The importance of research cannot be overstated. It forms the backbone of scientific progress and helps societies make informed decisions.

- Research involves systematic inquiry
- It uses rigorous methods
- Results are verifiable and reproducible
- Findings contribute to knowledge

## 1.2 Types of Research

There are several types of research, each serving different purposes:

| Type | Description | Example |
|------|-------------|---------|
| Basic | Expands fundamental knowledge | Theoretical physics |
| Applied | Solves practical problems | Medical treatments |
| Exploratory | Investigates new areas | Market research |

Basic research is crucial for long-term scientific advancement, while applied research addresses immediate practical needs.
'''
    
    print("Testing Creative Book Designer...")
    pdf_path = design_book(
        content=sample_content,
        title="Research Methodology Handbook",
        author="Academic Press",
        style="academic_green",
    )
    print(f"Generated: {pdf_path}")
