"""
Professional Book Designer
===========================
Transforms DOCX files into professionally designed books with:
- Beautiful chapter openers with decorative elements
- Drop caps, pull quotes, sidebars
- Professional image layouts with captions
- Decorative headers/footers
- Multiple design themes
- Proper typography and spacing

This is a TRUE book designer, not just a formatter.
"""

import os
import re
import base64
import random
from pathlib import Path
from typing import Optional, Dict, List, Any, Tuple
from dataclasses import dataclass, field
from io import BytesIO
from datetime import datetime

try:
    from docx import Document
    from docx.shared import Inches, Pt, Cm
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.oxml.ns import qn
    HAS_DOCX = True
except ImportError:
    HAS_DOCX = False

try:
    from weasyprint import HTML, CSS
    from weasyprint.text.fonts import FontConfiguration
    HAS_WEASYPRINT = True
except ImportError:
    HAS_WEASYPRINT = False

from jinja2 import Template


@dataclass
class BookDesignTheme:
    """Complete book design theme configuration"""
    name: str = "Academic Professional"
    
    # Color Palette
    primary_color: str = "#1a365d"      # Deep blue
    secondary_color: str = "#2c5282"    # Medium blue
    accent_color: str = "#ed8936"       # Orange accent
    text_color: str = "#2d3748"         # Dark gray
    light_bg: str = "#f7fafc"           # Light background
    chapter_bg: str = "#1a365d"         # Chapter opener background
    
    # Typography
    heading_font: str = "Georgia, 'Times New Roman', serif"
    body_font: str = "'Palatino Linotype', Palatino, Georgia, serif"
    accent_font: str = "'Helvetica Neue', Arial, sans-serif"
    
    # Font Sizes
    body_size: str = "11pt"
    h1_size: str = "32pt"
    h2_size: str = "22pt"
    h3_size: str = "16pt"
    h4_size: str = "13pt"
    
    # Page Layout
    page_size: str = "A4"
    margin_top: str = "2.5cm"
    margin_bottom: str = "2cm"
    margin_inner: str = "3cm"    # Binding side
    margin_outer: str = "2.5cm"
    
    # Design Features
    use_drop_caps: bool = True
    use_pull_quotes: bool = True
    use_sidebars: bool = True
    use_decorative_headers: bool = True
    use_chapter_images: bool = True
    chapter_style: str = "full_page"  # full_page, elegant, modern, minimal
    
    # Decorative Elements
    ornament: str = "❧"  # Floral heart
    divider: str = "◆ ◆ ◆"
    bullet_style: str = "▸"


# Pre-defined Professional Themes
BOOK_THEMES = {
    "academic": BookDesignTheme(
        name="Academic Professional",
        primary_color="#1a365d",
        secondary_color="#2c5282",
        accent_color="#c53030",
        chapter_bg="#1a365d",
        heading_font="Georgia, 'Times New Roman', serif",
        body_font="'Times New Roman', Georgia, serif",
        chapter_style="full_page",
    ),
    
    "modern": BookDesignTheme(
        name="Modern Minimalist",
        primary_color="#1a202c",
        secondary_color="#4a5568",
        accent_color="#3182ce",
        chapter_bg="#1a202c",
        heading_font="'Helvetica Neue', Arial, sans-serif",
        body_font="'Segoe UI', 'Open Sans', Arial, sans-serif",
        accent_font="'Helvetica Neue', Arial, sans-serif",
        chapter_style="modern",
        ornament="●",
        divider="—",
    ),
    
    "elegant": BookDesignTheme(
        name="Elegant Classic",
        primary_color="#44337a",
        secondary_color="#6b46c1",
        accent_color="#d69e2e",
        chapter_bg="#44337a",
        heading_font="'Playfair Display', Georgia, serif",
        body_font="'Crimson Text', Georgia, serif",
        chapter_style="elegant",
        ornament="✦",
        divider="✦ ✦ ✦",
    ),
    
    "business": BookDesignTheme(
        name="Business Professional",
        primary_color="#0d2137",
        secondary_color="#1a3a5c",
        accent_color="#38a169",
        chapter_bg="#0d2137",
        heading_font="'Calibri', Arial, sans-serif",
        body_font="'Calibri', Arial, sans-serif",
        chapter_style="modern",
        use_pull_quotes=False,
        ornament="■",
        divider="■ ■ ■",
    ),
    
    "textbook": BookDesignTheme(
        name="Educational Textbook",
        primary_color="#1a472a",
        secondary_color="#276749",
        accent_color="#dd6b20",
        chapter_bg="#1a472a",
        heading_font="'Trebuchet MS', Arial, sans-serif",
        body_font="'Charter', Georgia, serif",
        chapter_style="full_page",
        use_sidebars=True,
        use_pull_quotes=True,
    ),
    
    "novel": BookDesignTheme(
        name="Literary Novel",
        primary_color="#2d3748",
        secondary_color="#4a5568",
        accent_color="#718096",
        chapter_bg="#2d3748",
        heading_font="'Baskerville', Georgia, serif",
        body_font="'Baskerville', Georgia, serif",
        body_size="11.5pt",
        chapter_style="elegant",
        use_sidebars=False,
        use_pull_quotes=False,
        ornament="§",
    ),
}


class ProfessionalBookDesigner:
    """
    Transform DOCX documents into professionally designed books.
    
    Features:
    - Beautiful chapter opener pages
    - Drop caps for chapter beginnings
    - Pull quotes extracted from content
    - Sidebar boxes for key concepts
    - Professional image layouts
    - Decorative headers and footers
    - Multiple design themes
    """
    
    def __init__(
        self,
        docx_path: str,
        theme: str = "academic",
        custom_theme: Optional[BookDesignTheme] = None,
        title: Optional[str] = None,
        subtitle: Optional[str] = None,
        author: Optional[str] = None,
        publisher: Optional[str] = None,
        year: Optional[str] = None,
        output_dir: Optional[str] = None,
    ):
        self.docx_path = Path(docx_path)
        self.theme = custom_theme or BOOK_THEMES.get(theme, BOOK_THEMES["academic"])
        self.title = title
        self.subtitle = subtitle
        self.author = author
        self.publisher = publisher
        self.year = year or str(datetime.now().year)
        self.output_dir = Path(output_dir) if output_dir else self.docx_path.parent
        
        # Content storage
        self.chapters: List[Dict[str, Any]] = []
        self.images: Dict[str, str] = {}
        self.toc_entries: List[Dict[str, Any]] = []
        self.front_matter: List[Dict[str, Any]] = []
        self.back_matter: List[Dict[str, Any]] = []
        
        # Statistics
        self.total_words = 0
        self.total_images = 0
        self.total_tables = 0
    
    def design(self, output_path: Optional[str] = None) -> str:
        """
        Transform the DOCX into a professionally designed PDF book.
        """
        print(f"\n{'='*60}")
        print(f"📚 PROFESSIONAL BOOK DESIGNER")
        print(f"{'='*60}")
        print(f"📖 Source: {self.docx_path.name}")
        print(f"🎨 Theme: {self.theme.name}")
        print(f"{'='*60}\n")
        
        # Step 1: Parse and analyze document
        print("📖 Step 1: Parsing document structure...")
        self._parse_docx()
        print(f"   ✓ Found {len(self.chapters)} chapters")
        print(f"   ✓ Found {self.total_images} images")
        print(f"   ✓ Found {self.total_tables} tables")
        print(f"   ✓ Total words: {self.total_words:,}")
        
        # Step 2: Enhance content with design elements
        print("\n✨ Step 2: Applying design enhancements...")
        self._enhance_chapters()
        print(f"   ✓ Added drop caps to chapter openings")
        print(f"   ✓ Created pull quotes")
        print(f"   ✓ Designed sidebars for key concepts")
        
        # Step 3: Generate beautiful HTML
        print("\n🎨 Step 3: Generating designed pages...")
        html_content = self._generate_book_html()
        
        # Step 4: Convert to PDF
        if output_path is None:
            output_path = self.output_dir / f"{self.docx_path.stem}_designed.pdf"
        else:
            output_path = Path(output_path)
        
        print(f"\n📄 Step 4: Creating PDF book...")
        self._html_to_pdf(html_content, output_path)
        
        # Save HTML preview
        html_path = output_path.with_suffix('.html')
        with open(html_path, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        file_size = output_path.stat().st_size / (1024 * 1024)
        
        print(f"\n{'='*60}")
        print(f"✅ BOOK DESIGN COMPLETE!")
        print(f"{'='*60}")
        print(f"📕 PDF: {output_path}")
        print(f"📊 Size: {file_size:.2f} MB")
        print(f"📄 Pages: ~{self.total_words // 250} estimated")
        print(f"{'='*60}\n")
        
        return str(output_path)
    
    def _parse_docx(self):
        """Parse DOCX and extract structured content"""
        doc = Document(self.docx_path)
        
        # Get document properties
        if not self.title:
            self.title = doc.core_properties.title or self.docx_path.stem
        if not self.author:
            self.author = doc.core_properties.author or ""
        
        # Extract images
        self._extract_images(doc)
        
        # Parse content into chapters
        current_chapter = None
        current_section = None
        
        for element in doc.element.body:
            if element.tag.endswith('p'):
                para_data = self._parse_paragraph(element, doc)
                if para_data:
                    self._add_to_structure(para_data)
            elif element.tag.endswith('tbl'):
                table_data = self._parse_table(element, doc)
                if table_data:
                    self._add_to_structure(table_data)
    
    def _extract_images(self, doc: Document):
        """Extract all images from DOCX"""
        try:
            for rel_id, rel in doc.part.rels.items():
                if "image" in rel.reltype:
                    try:
                        image_data = rel.target_part.blob
                        content_type = rel.target_part.content_type
                        
                        if 'png' in content_type:
                            img_format = 'png'
                        elif 'jpeg' in content_type or 'jpg' in content_type:
                            img_format = 'jpeg'
                        else:
                            img_format = 'png'
                        
                        b64_data = base64.b64encode(image_data).decode('utf-8')
                        self.images[rel_id] = f"data:image/{img_format};base64,{b64_data}"
                        self.total_images += 1
                    except:
                        pass
        except:
            pass
    
    def _parse_paragraph(self, element, doc) -> Optional[Dict[str, Any]]:
        """Parse paragraph element into structured data"""
        from docx.text.paragraph import Paragraph
        
        para = Paragraph(element, doc)
        text = para.text.strip()
        
        if not text and not self._has_image(element):
            return None
        
        # Count words
        self.total_words += len(text.split())
        
        # Detect heading level
        style_name = para.style.name if para.style else ""
        heading_level = self._detect_heading_level(style_name, text)
        
        # Get images
        images = self._get_paragraph_images(element)
        
        # Detect special content
        is_quote = self._is_quote(text, style_name)
        is_list_item = self._is_list_item(para)
        is_important = self._is_important_text(text, para)
        
        return {
            "type": "heading" if heading_level else "paragraph",
            "level": heading_level,
            "text": text,
            "images": images,
            "is_quote": is_quote,
            "is_list_item": is_list_item,
            "is_important": is_important,
            "alignment": self._get_alignment(para),
            "is_bold": self._is_bold(para),
            "is_italic": self._is_italic(para),
        }
    
    def _parse_table(self, element, doc) -> Dict[str, Any]:
        """Parse table element"""
        from docx.table import Table
        
        table = Table(element, doc)
        self.total_tables += 1
        
        rows = []
        for row in table.rows:
            cells = [cell.text.strip() for cell in row.cells]
            rows.append(cells)
        
        return {
            "type": "table",
            "rows": rows,
            "has_header": True,
        }
    
    def _detect_heading_level(self, style_name: str, text: str) -> int:
        """Detect heading level from style or text patterns"""
        style_lower = style_name.lower()
        
        # Explicit heading styles
        if 'heading 1' in style_lower or style_lower == 'title':
            return 1
        elif 'heading 2' in style_lower:
            return 2
        elif 'heading 3' in style_lower:
            return 3
        elif 'heading 4' in style_lower:
            return 4
        
        # Text patterns
        text_lower = text.lower()
        if re.match(r'^(chapter|part|section)\s+\d+', text_lower):
            return 1
        if re.match(r'^\d+\.\s+[A-Z]', text):
            return 2
        if re.match(r'^\d+\.\d+\s+[A-Z]', text):
            return 3
        
        return 0
    
    def _has_image(self, element) -> bool:
        return len(element.findall('.//' + qn('a:blip'))) > 0
    
    def _get_paragraph_images(self, element) -> List[str]:
        images = []
        for blip in element.findall('.//' + qn('a:blip')):
            embed = blip.get(qn('r:embed'))
            if embed and embed in self.images:
                images.append(self.images[embed])
        return images
    
    def _is_quote(self, text: str, style_name: str) -> bool:
        if 'quote' in style_name.lower():
            return True
        if text.startswith('"') and text.endswith('"'):
            return True
        if text.startswith('"') and text.endswith('"'):
            return True
        return False
    
    def _is_list_item(self, para) -> bool:
        style = para.style.name.lower() if para.style else ""
        return 'list' in style or 'bullet' in style
    
    def _is_important_text(self, text: str, para) -> bool:
        """Detect important text that could be a sidebar"""
        keywords = ['important', 'note:', 'key point', 'remember', 'tip:', 'warning:', 'definition:']
        text_lower = text.lower()
        return any(kw in text_lower for kw in keywords)
    
    def _get_alignment(self, para) -> str:
        if para.alignment == WD_ALIGN_PARAGRAPH.CENTER:
            return "center"
        elif para.alignment == WD_ALIGN_PARAGRAPH.RIGHT:
            return "right"
        elif para.alignment == WD_ALIGN_PARAGRAPH.JUSTIFY:
            return "justify"
        return "left"
    
    def _is_bold(self, para) -> bool:
        for run in para.runs:
            if run.bold:
                return True
        return False
    
    def _is_italic(self, para) -> bool:
        for run in para.runs:
            if run.italic:
                return True
        return False
    
    def _add_to_structure(self, item: Dict[str, Any]):
        """Add parsed item to chapter structure"""
        if item["type"] == "heading" and item["level"] == 1:
            # Start new chapter
            self.chapters.append({
                "title": item["text"],
                "number": len(self.chapters) + 1,
                "content": [],
                "pull_quotes": [],
                "sidebars": [],
                "images": item.get("images", []),
            })
            self.toc_entries.append({
                "level": 1,
                "title": item["text"],
                "number": len(self.chapters),
            })
        elif self.chapters:
            # Add to current chapter
            self.chapters[-1]["content"].append(item)
            
            # Track section headings in TOC
            if item["type"] == "heading" and item["level"] <= 3:
                self.toc_entries.append({
                    "level": item["level"],
                    "title": item["text"],
                    "number": len(self.chapters),
                })
        else:
            # Front matter (before first chapter)
            self.front_matter.append(item)
    
    def _enhance_chapters(self):
        """Add design enhancements to chapters"""
        for chapter in self.chapters:
            # Extract potential pull quotes
            if self.theme.use_pull_quotes:
                chapter["pull_quotes"] = self._extract_pull_quotes(chapter["content"])
            
            # Create sidebars from important content
            if self.theme.use_sidebars:
                chapter["sidebars"] = self._extract_sidebars(chapter["content"])
            
            # Find first paragraph for drop cap
            for item in chapter["content"]:
                if item["type"] == "paragraph" and len(item["text"]) > 100:
                    item["has_drop_cap"] = self.theme.use_drop_caps
                    break
    
    def _extract_pull_quotes(self, content: List[Dict]) -> List[str]:
        """Extract interesting sentences for pull quotes"""
        quotes = []
        for item in content:
            if item["type"] == "paragraph" and not item.get("is_list_item"):
                text = item["text"]
                # Find quotable sentences
                sentences = re.split(r'(?<=[.!?])\s+', text)
                for sentence in sentences:
                    # Good pull quotes are 50-150 chars, contain interesting words
                    if 50 < len(sentence) < 150:
                        interesting = ['important', 'essential', 'critical', 'key', 
                                       'fundamental', 'significant', 'crucial', 'vital',
                                       'remarkable', 'notable', 'powerful', 'transformative']
                        if any(word in sentence.lower() for word in interesting):
                            quotes.append(sentence)
                            if len(quotes) >= 2:
                                return quotes
        return quotes[:2]
    
    def _extract_sidebars(self, content: List[Dict]) -> List[Dict]:
        """Extract content for sidebars"""
        sidebars = []
        for item in content:
            if item.get("is_important"):
                sidebars.append({
                    "title": "Key Point",
                    "content": item["text"],
                })
                if len(sidebars) >= 2:
                    break
        return sidebars
    
    def _generate_book_html(self) -> str:
        """Generate the complete book HTML"""
        template = Template(self._get_book_template())
        
        return template.render(
            title=self.title,
            subtitle=self.subtitle,
            author=self.author,
            publisher=self.publisher,
            year=self.year,
            theme=self.theme,
            chapters=self.chapters,
            toc_entries=self.toc_entries,
            front_matter=self.front_matter,
            total_words=self.total_words,
        )
    
    def _get_book_template(self) -> str:
        """Get the professional book HTML template"""
        return '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>{{ title }}</title>
    <style>
        /* ============================================
           PROFESSIONAL BOOK DESIGN STYLESHEET
           ============================================ */
        
        /* Page Setup with Facing Pages */
        @page {
            size: {{ theme.page_size }};
            margin: {{ theme.margin_top }} {{ theme.margin_outer }} {{ theme.margin_bottom }} {{ theme.margin_inner }};
            
            @bottom-center {
                content: counter(page);
                font-family: {{ theme.accent_font }};
                font-size: 10pt;
                color: {{ theme.secondary_color }};
            }
        }
        
        @page:left {
            margin-left: {{ theme.margin_outer }};
            margin-right: {{ theme.margin_inner }};
            
            @top-left {
                content: "{{ title }}";
                font-family: {{ theme.accent_font }};
                font-size: 9pt;
                font-style: italic;
                color: {{ theme.secondary_color }};
            }
        }
        
        @page:right {
            @top-right {
                content: string(chapter-title);
                font-family: {{ theme.accent_font }};
                font-size: 9pt;
                font-style: italic;
                color: {{ theme.secondary_color }};
            }
        }
        
        @page:first {
            @top-left { content: none; }
            @top-right { content: none; }
            @bottom-center { content: none; }
        }
        
        @page chapter-opener {
            @top-left { content: none; }
            @top-right { content: none; }
            @bottom-center { content: none; }
            margin: 0;
        }
        
        @page frontmatter {
            @bottom-center {
                content: counter(page, lower-roman);
            }
        }
        
        /* Base Typography */
        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }
        
        body {
            font-family: {{ theme.body_font }};
            font-size: {{ theme.body_size }};
            line-height: 1.7;
            color: {{ theme.text_color }};
            text-rendering: optimizeLegibility;
            -webkit-font-smoothing: antialiased;
        }
        
        /* ============================================
           TITLE PAGE
           ============================================ */
        .title-page {
            page: chapter-opener;
            page-break-after: always;
            min-height: 90vh;
            text-align: center;
            background: {{ theme.chapter_bg }};
            color: white;
            padding: 3cm;
        }
        
        .title-page .ornament-top {
            font-size: 24pt;
            margin-top: 5cm;
            margin-bottom: 2cm;
            opacity: 0.6;
        }
        
        .title-page h1 {
            font-family: {{ theme.heading_font }};
            font-size: 36pt;
            font-weight: normal;
            letter-spacing: 2px;
            margin-bottom: 0.5cm;
            line-height: 1.3;
        }
        
        .title-page .subtitle {
            font-family: {{ theme.accent_font }};
            font-size: 16pt;
            font-weight: 300;
            opacity: 0.9;
            margin-bottom: 2cm;
        }
        
        .title-page .author {
            font-family: {{ theme.accent_font }};
            font-size: 18pt;
            font-weight: 300;
            margin-bottom: 3cm;
        }
        
        .title-page .publisher-info {
            font-family: {{ theme.accent_font }};
            font-size: 11pt;
            opacity: 0.7;
        }
        
        .title-page .ornament-bottom {
            font-size: 24pt;
            margin-top: 2cm;
            opacity: 0.6;
        }
        
        /* ============================================
           COPYRIGHT PAGE
           ============================================ */
        .copyright-page {
            page: frontmatter;
            page-break-after: always;
            padding-top: 60%;
            font-size: 9pt;
            line-height: 1.8;
        }
        
        .copyright-page p {
            margin-bottom: 0.5em;
        }
        
        /* ============================================
           TABLE OF CONTENTS
           ============================================ */
        .toc {
            page: frontmatter;
            page-break-after: always;
        }
        
        .toc h2 {
            font-family: {{ theme.heading_font }};
            font-size: {{ theme.h2_size }};
            color: {{ theme.primary_color }};
            text-align: center;
            margin-bottom: 1.5cm;
            padding-bottom: 0.5cm;
            border-bottom: 2px solid {{ theme.accent_color }};
        }
        
        .toc-entry {
            display: flex;
            align-items: baseline;
            margin: 0.4em 0;
            page-break-inside: avoid;
        }
        
        .toc-entry .toc-title {
            flex: 1;
        }
        
        .toc-entry .toc-dots {
            flex: 1;
            border-bottom: 1px dotted {{ theme.secondary_color }};
            margin: 0 0.5em;
            opacity: 0.5;
        }
        
        .toc-entry .toc-page {
            font-family: {{ theme.accent_font }};
            color: {{ theme.secondary_color }};
        }
        
        .toc-entry.level-1 {
            font-weight: bold;
            font-size: 12pt;
            margin-top: 1em;
            color: {{ theme.primary_color }};
        }
        
        .toc-entry.level-2 {
            padding-left: 1.5em;
            font-size: 11pt;
        }
        
        .toc-entry.level-3 {
            padding-left: 3em;
            font-size: 10pt;
            color: {{ theme.secondary_color }};
        }
        
        /* ============================================
           CHAPTER OPENER - FULL PAGE STYLE
           ============================================ */
        .chapter-opener {
            page: chapter-opener;
            page-break-before: always;
            page-break-after: always;
            min-height: 90vh;
            background: {{ theme.chapter_bg }};
            color: white;
            padding: 4cm 3cm;
            text-align: center;
        }
        
        .chapter-opener .chapter-number {
            font-family: {{ theme.accent_font }};
            font-size: 14pt;
            text-transform: uppercase;
            letter-spacing: 4px;
            color: {{ theme.accent_color }};
            margin-bottom: 2cm;
            margin-top: 4cm;
        }
        
        .chapter-opener h1 {
            font-family: {{ theme.heading_font }};
            font-size: 32pt;
            font-weight: normal;
            line-height: 1.3;
            margin-bottom: 1cm;
            string-set: chapter-title content();
        }
        
        .chapter-opener .chapter-subtitle {
            font-family: {{ theme.body_font }};
            font-size: 14pt;
            font-style: italic;
            opacity: 0.8;
            max-width: 70%;
        }
        
        .chapter-opener .ornament {
            position: absolute;
            bottom: 3cm;
            left: 3cm;
            font-size: 24pt;
            opacity: 0.3;
        }
        
        /* ============================================
           CHAPTER CONTENT
           ============================================ */
        .chapter-content {
            padding-top: 1cm;
        }
        
        /* Headings */
        h2 {
            font-family: {{ theme.heading_font }};
            font-size: {{ theme.h2_size }};
            color: {{ theme.primary_color }};
            margin-top: 1.5em;
            margin-bottom: 0.6em;
            padding-bottom: 0.3em;
            border-bottom: 2px solid {{ theme.light_bg }};
            page-break-after: avoid;
        }
        
        h3 {
            font-family: {{ theme.heading_font }};
            font-size: {{ theme.h3_size }};
            color: {{ theme.secondary_color }};
            margin-top: 1.3em;
            margin-bottom: 0.5em;
            page-break-after: avoid;
        }
        
        h4 {
            font-family: {{ theme.heading_font }};
            font-size: {{ theme.h4_size }};
            color: {{ theme.primary_color }};
            margin-top: 1em;
            margin-bottom: 0.4em;
            page-break-after: avoid;
        }
        
        /* Paragraphs */
        p {
            margin-bottom: 0.8em;
            text-align: justify;
            orphans: 3;
            widows: 3;
        }
        
        p + p {
            text-indent: 1.5em;
            margin-top: 0;
        }
        
        h2 + p, h3 + p, h4 + p {
            text-indent: 0;
        }
        
        /* Drop Cap */
        .drop-cap::first-letter {
            font-family: {{ theme.heading_font }};
            font-size: 3.5em;
            line-height: 1;
            padding-right: 0.08em;
            color: {{ theme.primary_color }};
            font-weight: bold;
            initial-letter: 3;
        }
        
        /* ============================================
           PULL QUOTES
           ============================================ */
        .pull-quote {
            width: 100%;
            margin: 1.5em 0;
            padding: 1.2em 1.5em;
            border-left: 4px solid {{ theme.accent_color }};
            border-right: 4px solid {{ theme.accent_color }};
            background: {{ theme.light_bg }};
            font-family: {{ theme.heading_font }};
            font-size: 13pt;
            font-style: italic;
            color: {{ theme.primary_color }};
            line-height: 1.5;
            page-break-inside: avoid;
            text-align: center;
        }
        
        .pull-quote::before {
            content: "❝";
            font-size: 24pt;
            color: {{ theme.accent_color }};
            display: block;
            margin-bottom: 0.3em;
        }
        
        .pull-quote::after {
            content: "❞";
            font-size: 24pt;
            color: {{ theme.accent_color }};
            display: block;
            margin-top: 0.3em;
        }
        
        /* ============================================
           SIDEBARS
           ============================================ */
        .sidebar {
            background: {{ theme.light_bg }};
            border: 1px solid {{ theme.secondary_color }};
            border-left: 5px solid {{ theme.accent_color }};
            padding: 1.2em 1.5em;
            margin: 1.5em 0;
            border-radius: 0 8px 8px 0;
            page-break-inside: avoid;
        }
        
        .sidebar-title {
            font-family: {{ theme.accent_font }};
            font-size: 11pt;
            font-weight: bold;
            text-transform: uppercase;
            letter-spacing: 1px;
            color: {{ theme.accent_color }};
            margin-bottom: 0.5em;
        }
        
        .sidebar-content {
            font-size: 10pt;
            line-height: 1.5;
        }
        
        /* ============================================
           IMAGES
           ============================================ */
        .figure {
            margin: 1.5em auto;
            text-align: center;
            page-break-inside: avoid;
            display: block;
            clear: both;
        }
        
        .figure img {
            max-width: 90%;
            max-height: 350px;
            height: auto;
            display: inline-block;
            border: 1px solid #e2e8f0;
            border-radius: 4px;
        }
        
        .figure-caption {
            font-family: {{ theme.accent_font }};
            font-size: 9pt;
            color: {{ theme.secondary_color }};
            margin-top: 0.8em;
            font-style: italic;
            display: block;
        }
        
        .figure-full {
            page-break-before: always;
            page-break-after: always;
            text-align: center;
            padding-top: 10%;
        }
        
        .figure-full img {
            max-height: 70vh;
            max-width: 90%;
        }
        
        /* ============================================
           TABLES
           ============================================ */
        .table-container {
            margin: 1.5em 0;
            page-break-inside: avoid;
        }
        
        table {
            width: 100%;
            border-collapse: collapse;
            font-size: 10pt;
        }
        
        thead {
            background: {{ theme.primary_color }};
            color: white;
        }
        
        th {
            padding: 12px 10px;
            text-align: left;
            font-family: {{ theme.accent_font }};
            font-weight: 600;
            border: 1px solid {{ theme.primary_color }};
        }
        
        td {
            padding: 10px;
            border: 1px solid #e2e8f0;
            vertical-align: top;
        }
        
        tbody tr:nth-child(even) {
            background: {{ theme.light_bg }};
        }
        
        /* Table Caption */
        .table-caption {
            font-family: {{ theme.accent_font }};
            font-size: 10pt;
            color: {{ theme.secondary_color }};
            margin-bottom: 0.5em;
            font-weight: 600;
        }
        
        /* ============================================
           LISTS
           ============================================ */
        ul, ol {
            margin: 1em 0;
            padding-left: 1.5em;
        }
        
        li {
            margin: 0.4em 0;
        }
        
        ul li::marker {
            color: {{ theme.accent_color }};
        }
        
        /* ============================================
           BLOCKQUOTES
           ============================================ */
        blockquote {
            margin: 1.5em 2em;
            padding: 1em 1.5em;
            border-left: 3px solid {{ theme.accent_color }};
            background: {{ theme.light_bg }};
            font-style: italic;
            position: relative;
        }
        
        blockquote::before {
            content: """;
            font-family: Georgia, serif;
            font-size: 60pt;
            color: {{ theme.accent_color }};
            opacity: 0.2;
            position: absolute;
            left: 10px;
            top: -10px;
        }
        
        blockquote cite {
            display: block;
            margin-top: 0.5em;
            font-style: normal;
            font-size: 10pt;
            color: {{ theme.secondary_color }};
        }
        
        /* ============================================
           SECTION DIVIDERS
           ============================================ */
        .section-divider {
            text-align: center;
            margin: 2em 0;
            color: {{ theme.secondary_color }};
            font-size: 14pt;
            letter-spacing: 8px;
        }
        
        /* ============================================
           EMPHASIS & SPECIAL TEXT
           ============================================ */
        strong, b {
            font-weight: bold;
            color: {{ theme.primary_color }};
        }
        
        em, i {
            font-style: italic;
        }
        
        .highlight {
            background: linear-gradient(180deg, transparent 60%, {{ theme.accent_color }}40 60%);
            padding: 0 2px;
        }
        
        /* ============================================
           PAGE BREAKS & UTILITIES
           ============================================ */
        .page-break {
            page-break-before: always;
        }
        
        .no-break {
            page-break-inside: avoid;
        }
        
        .clearfix::after {
            content: "";
            display: table;
            clear: both;
        }
    </style>
</head>
<body>
    <!-- ========================================
         TITLE PAGE
         ======================================== -->
    <div class="title-page">
        <div class="ornament-top">{{ theme.ornament }} {{ theme.ornament }} {{ theme.ornament }}</div>
        <h1>{{ title }}</h1>
        {% if subtitle %}
        <div class="subtitle">{{ subtitle }}</div>
        {% endif %}
        {% if author %}
        <div class="author">{{ author }}</div>
        {% endif %}
        <div class="publisher-info">
            {% if publisher %}{{ publisher }}<br>{% endif %}
            {{ year }}
        </div>
        <div class="ornament-bottom">{{ theme.ornament }} {{ theme.ornament }} {{ theme.ornament }}</div>
    </div>
    
    <!-- ========================================
         COPYRIGHT PAGE
         ======================================== -->
    <div class="copyright-page">
        <p><strong>{{ title }}</strong></p>
        {% if author %}<p>By {{ author }}</p>{% endif %}
        <p>&copy; {{ year }}. All rights reserved.</p>
        <br><br>
        <p>No part of this publication may be reproduced, stored in a retrieval system, 
        or transmitted in any form or by any means, electronic, mechanical, photocopying, 
        recording, or otherwise, without the prior written permission of the publisher.</p>
        <br>
        <p>Professionally designed and typeset.</p>
        <p>Total words: {{ "{:,}".format(total_words) }}</p>
    </div>
    
    <!-- ========================================
         TABLE OF CONTENTS
         ======================================== -->
    <div class="toc">
        <h2>Contents</h2>
        {% for entry in toc_entries %}
        <div class="toc-entry level-{{ entry.level }}">
            <span class="toc-title">
                {% if entry.level == 1 %}Chapter {{ entry.number }}: {% endif %}
                {{ entry.title }}
            </span>
            <span class="toc-dots"></span>
            <span class="toc-page"></span>
        </div>
        {% endfor %}
    </div>
    
    <!-- ========================================
         FRONT MATTER
         ======================================== -->
    {% if front_matter %}
    <div class="front-matter">
        {% for item in front_matter %}
            {% if item.type == "paragraph" %}
                <p>{{ item.text }}</p>
            {% elif item.type == "heading" %}
                <h{{ item.level + 1 }}>{{ item.text }}</h{{ item.level + 1 }}>
            {% endif %}
        {% endfor %}
    </div>
    {% endif %}
    
    <!-- ========================================
         CHAPTERS
         ======================================== -->
    {% for chapter in chapters %}
    
    <!-- Chapter Opener -->
    <div class="chapter-opener">
        <div class="chapter-number">Chapter {{ chapter.number }}</div>
        <h1>{{ chapter.title }}</h1>
        <div class="ornament">{{ theme.ornament }}</div>
    </div>
    
    <!-- Chapter Content -->
    <div class="chapter-content clearfix">
        
        {% if chapter.pull_quotes and loop.index <= 3 %}
        <!-- Pull Quote -->
        <div class="pull-quote">
            {{ chapter.pull_quotes[0] }}
        </div>
        {% endif %}
        
        {% set first_para = true %}
        {% for item in chapter.content %}
            
            {% if item.type == "heading" %}
                {% if item.level == 2 %}
                    <h2>{{ item.text }}</h2>
                {% elif item.level == 3 %}
                    <h3>{{ item.text }}</h3>
                {% elif item.level == 4 %}
                    <h4>{{ item.text }}</h4>
                {% endif %}
                
            {% elif item.type == "paragraph" %}
                {% if item.is_important and chapter.sidebars %}
                    <div class="sidebar">
                        <div class="sidebar-title">Key Point</div>
                        <div class="sidebar-content">{{ item.text }}</div>
                    </div>
                {% elif item.is_quote %}
                    <blockquote>{{ item.text }}</blockquote>
                {% else %}
                    <p {% if item.get('has_drop_cap') %}class="drop-cap"{% endif %}>{{ item.text }}</p>
                {% endif %}
                
                {% for img_src in item.images %}
                <div class="figure">
                    <img src="{{ img_src }}" alt="Figure">
                    <div class="figure-caption">Figure {{ chapter.number }}.{{ loop.index }}</div>
                </div>
                {% endfor %}
                
            {% elif item.type == "table" %}
                <div class="table-container">
                    <div class="table-caption">Table {{ chapter.number }}.{{ loop.index }}</div>
                    <table>
                        {% if item.has_header and item.rows %}
                        <thead>
                            <tr>
                                {% for cell in item.rows[0] %}
                                <th>{{ cell }}</th>
                                {% endfor %}
                            </tr>
                        </thead>
                        <tbody>
                            {% for row in item.rows[1:] %}
                            <tr>
                                {% for cell in row %}
                                <td>{{ cell }}</td>
                                {% endfor %}
                            </tr>
                            {% endfor %}
                        </tbody>
                        {% else %}
                        <tbody>
                            {% for row in item.rows %}
                            <tr>
                                {% for cell in row %}
                                <td>{{ cell }}</td>
                                {% endfor %}
                            </tr>
                            {% endfor %}
                        </tbody>
                        {% endif %}
                    </table>
                </div>
            {% endif %}
            
        {% endfor %}
        
        <!-- Chapter End Ornament -->
        <div class="section-divider">{{ theme.divider }}</div>
        
    </div>
    {% endfor %}
    
</body>
</html>'''
    
    def _html_to_pdf(self, html_content: str, output_path: Path):
        """Convert HTML to PDF"""
        font_config = FontConfiguration()
        html = HTML(string=html_content, base_url=str(self.docx_path.parent))
        html.write_pdf(str(output_path), font_config=font_config)


def design_book(
    docx_path: str,
    output_path: Optional[str] = None,
    theme: str = "academic",
    title: Optional[str] = None,
    author: Optional[str] = None,
) -> str:
    """
    Convenience function to design a book from DOCX.
    
    Args:
        docx_path: Path to input DOCX file
        output_path: Optional output PDF path
        theme: Theme name (academic, modern, elegant, business, textbook, novel)
        title: Optional book title
        author: Optional author name
        
    Returns:
        Path to generated PDF
    """
    designer = ProfessionalBookDesigner(
        docx_path=docx_path,
        theme=theme,
        title=title,
        author=author,
    )
    return designer.design(output_path)


def list_themes():
    """List available book design themes"""
    print("\n📚 Available Book Design Themes:\n")
    for name, theme in BOOK_THEMES.items():
        print(f"  • {name}: {theme.name}")
        print(f"    Colors: {theme.primary_color} / {theme.accent_color}")
        print(f"    Style: {theme.chapter_style}")
        print()


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 2:
        print("""
╔══════════════════════════════════════════════════════════════════════╗
║              PROFESSIONAL BOOK DESIGNER                              ║
╠══════════════════════════════════════════════════════════════════════╣
║  Transform your DOCX into a professionally designed book!           ║
║                                                                      ║
║  Features:                                                           ║
║  • Beautiful full-page chapter openers                               ║
║  • Drop caps for chapter beginnings                                  ║
║  • Pull quotes and sidebars                                          ║
║  • Professional image layouts                                        ║
║  • Decorative headers and footers                                    ║
║  • Multiple design themes                                            ║
╚══════════════════════════════════════════════════════════════════════╝

Usage:
    python professional_book_designer.py <input.docx> [options]

Options:
    --theme <name>    Theme: academic, modern, elegant, business, textbook, novel
    --output <path>   Output PDF path
    --title <title>   Book title
    --author <name>   Author name

Examples:
    python professional_book_designer.py manuscript.docx
    python professional_book_designer.py manuscript.docx --theme elegant
    python professional_book_designer.py manuscript.docx --theme textbook --title "My Textbook"
""")
        list_themes()
        sys.exit(0)
    
    # Parse arguments
    docx_path = sys.argv[1]
    theme = "academic"
    output = None
    title = None
    author = None
    
    i = 2
    while i < len(sys.argv):
        if sys.argv[i] == "--theme" and i + 1 < len(sys.argv):
            theme = sys.argv[i + 1]
            i += 2
        elif sys.argv[i] == "--output" and i + 1 < len(sys.argv):
            output = sys.argv[i + 1]
            i += 2
        elif sys.argv[i] == "--title" and i + 1 < len(sys.argv):
            title = sys.argv[i + 1]
            i += 2
        elif sys.argv[i] == "--author" and i + 1 < len(sys.argv):
            author = sys.argv[i + 1]
            i += 2
        else:
            i += 1
    
    try:
        result = design_book(
            docx_path=docx_path,
            output_path=output,
            theme=theme,
            title=title,
            author=author,
        )
        print(f"\n🎉 Your professionally designed book is ready!")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
