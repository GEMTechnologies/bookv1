"""
DOCX to Beautiful PDF Converter
================================
Converts existing DOCX files with content, images, tables into professionally
designed PDFs without needing a graphic designer.

Features:
- Preserves all existing content (text, images, tables, lists)
- Applies professional academic/book styling
- Handles large documents (1000+ pages)
- Customizable themes and layouts
- Automatic table of contents generation
- Chapter detection and formatting
"""

import os
import re
import base64
import tempfile
from pathlib import Path
from typing import Optional, Dict, List, Any, Tuple
from dataclasses import dataclass, field
from io import BytesIO

try:
    from docx import Document
    from docx.shared import Inches, Pt, Cm
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.enum.table import WD_TABLE_ALIGNMENT
    from docx.oxml.ns import qn
    HAS_DOCX = True
except ImportError:
    HAS_DOCX = False
    print("Warning: python-docx not installed. Run: pip install python-docx")

try:
    from weasyprint import HTML, CSS
    from weasyprint.text.fonts import FontConfiguration
    HAS_WEASYPRINT = True
except ImportError:
    HAS_WEASYPRINT = False
    print("Warning: WeasyPrint not installed. Run: pip install weasyprint")

try:
    from jinja2 import Template
    HAS_JINJA = True
except ImportError:
    HAS_JINJA = False
    print("Warning: Jinja2 not installed. Run: pip install jinja2")

try:
    from PIL import Image
    HAS_PIL = True
except ImportError:
    HAS_PIL = False


@dataclass
class ThemeConfig:
    """Configuration for PDF styling theme"""
    # Colors
    primary_color: str = "#1a365d"  # Dark blue
    secondary_color: str = "#2c5282"
    accent_color: str = "#3182ce"
    text_color: str = "#1a202c"
    light_bg: str = "#f7fafc"
    
    # Fonts
    heading_font: str = "Georgia, 'Times New Roman', serif"
    body_font: str = "'Segoe UI', 'Open Sans', Arial, sans-serif"
    
    # Sizes
    body_font_size: str = "11pt"
    h1_size: str = "28pt"
    h2_size: str = "22pt"
    h3_size: str = "16pt"
    h4_size: str = "14pt"
    
    # Page settings
    page_size: str = "A4"
    margin_top: str = "2.5cm"
    margin_bottom: str = "2.5cm"
    margin_left: str = "3cm"
    margin_right: str = "2.5cm"
    
    # Layout
    line_height: str = "1.6"
    paragraph_spacing: str = "0.8em"
    
    # Features
    include_toc: bool = True
    include_header: bool = True
    include_footer: bool = True
    chapter_on_new_page: bool = True


# Pre-defined themes
THEMES = {
    "academic": ThemeConfig(
        primary_color="#1a365d",
        secondary_color="#2c5282",
        accent_color="#3182ce",
        heading_font="Georgia, 'Times New Roman', serif",
        body_font="'Times New Roman', Georgia, serif",
        body_font_size="12pt",
        line_height="1.8",
    ),
    "modern": ThemeConfig(
        primary_color="#1e3a5f",
        secondary_color="#2d4a6f",
        accent_color="#4a90d9",
        heading_font="'Helvetica Neue', Arial, sans-serif",
        body_font="'Segoe UI', 'Open Sans', Arial, sans-serif",
        body_font_size="11pt",
        line_height="1.6",
    ),
    "elegant": ThemeConfig(
        primary_color="#2d3748",
        secondary_color="#4a5568",
        accent_color="#805ad5",
        heading_font="'Palatino Linotype', Palatino, Georgia, serif",
        body_font="'Palatino Linotype', Palatino, Georgia, serif",
        body_font_size="11.5pt",
        line_height="1.7",
    ),
    "professional": ThemeConfig(
        primary_color="#0d2137",
        secondary_color="#1a3a5c",
        accent_color="#2b6cb0",
        heading_font="'Calibri', Arial, sans-serif",
        body_font="'Calibri', Arial, sans-serif",
        body_font_size="11pt",
        line_height="1.5",
    ),
    "textbook": ThemeConfig(
        primary_color="#1a472a",
        secondary_color="#2d5a3d",
        accent_color="#38a169",
        heading_font="Georgia, 'Times New Roman', serif",
        body_font="'Charter', Georgia, serif",
        body_font_size="11pt",
        line_height="1.65",
        margin_left="3.5cm",
        margin_right="2cm",
    ),
}


class DOCXToBeautifulPDF:
    """
    Convert DOCX files to beautifully formatted PDFs.
    
    Usage:
        converter = DOCXToBeautifulPDF("input.docx", theme="academic")
        converter.convert("output.pdf")
    """
    
    def __init__(
        self,
        docx_path: str,
        theme: str = "academic",
        custom_theme: Optional[ThemeConfig] = None,
        title: Optional[str] = None,
        author: Optional[str] = None,
        output_dir: Optional[str] = None
    ):
        self.docx_path = Path(docx_path)
        self.theme = custom_theme or THEMES.get(theme, THEMES["academic"])
        self.title = title
        self.author = author
        self.output_dir = Path(output_dir) if output_dir else self.docx_path.parent
        
        # Content storage
        self.content_blocks: List[Dict[str, Any]] = []
        self.images: Dict[str, str] = {}  # filename -> base64
        self.toc_entries: List[Dict[str, Any]] = []
        self.chapter_count = 0
        
        # Ensure dependencies
        if not HAS_DOCX:
            raise ImportError("python-docx is required. Install with: pip install python-docx")
        if not HAS_WEASYPRINT:
            raise ImportError("WeasyPrint is required. Install with: pip install weasyprint")
    
    def convert(self, output_path: Optional[str] = None) -> str:
        """
        Convert the DOCX to a beautifully formatted PDF.
        
        Args:
            output_path: Optional output path. If not provided, uses input name with .pdf
            
        Returns:
            Path to the generated PDF
        """
        print(f"📖 Loading DOCX: {self.docx_path}")
        
        # Parse DOCX content
        self._parse_docx()
        
        print(f"   Found {len(self.content_blocks)} content blocks")
        print(f"   Found {len(self.images)} images")
        print(f"   Found {len(self.toc_entries)} TOC entries")
        
        # Generate HTML
        print("🎨 Generating styled HTML...")
        html_content = self._generate_html()
        
        # Convert to PDF
        if output_path is None:
            output_path = self.output_dir / f"{self.docx_path.stem}_formatted.pdf"
        else:
            output_path = Path(output_path)
        
        print(f"📄 Converting to PDF: {output_path}")
        self._html_to_pdf(html_content, output_path)
        
        # Also save HTML for debugging/preview
        html_path = output_path.with_suffix('.html')
        with open(html_path, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        file_size = output_path.stat().st_size / (1024 * 1024)
        print(f"✅ PDF generated: {output_path} ({file_size:.2f} MB)")
        
        return str(output_path)
    
    def _parse_docx(self):
        """Parse DOCX file and extract all content"""
        doc = Document(self.docx_path)
        
        # Extract title from document properties if not provided
        if not self.title:
            self.title = doc.core_properties.title or self.docx_path.stem
        if not self.author:
            self.author = doc.core_properties.author or ""
        
        # Extract images from document
        self._extract_images(doc)
        
        # Parse paragraphs and tables
        for element in doc.element.body:
            if element.tag.endswith('p'):
                self._parse_paragraph(element, doc)
            elif element.tag.endswith('tbl'):
                self._parse_table(element, doc)
    
    def _extract_images(self, doc: Document):
        """Extract all images from DOCX"""
        try:
            for rel_id, rel in doc.part.rels.items():
                if "image" in rel.reltype:
                    try:
                        image_data = rel.target_part.blob
                        # Get image format
                        content_type = rel.target_part.content_type
                        if 'png' in content_type:
                            img_format = 'png'
                        elif 'jpeg' in content_type or 'jpg' in content_type:
                            img_format = 'jpeg'
                        elif 'gif' in content_type:
                            img_format = 'gif'
                        else:
                            img_format = 'png'
                        
                        # Convert to base64
                        b64_data = base64.b64encode(image_data).decode('utf-8')
                        self.images[rel_id] = f"data:image/{img_format};base64,{b64_data}"
                    except Exception as e:
                        print(f"   Warning: Could not extract image {rel_id}: {e}")
        except Exception as e:
            print(f"   Warning: Error extracting images: {e}")
    
    def _parse_paragraph(self, element, doc: Document):
        """Parse a paragraph element"""
        from docx.text.paragraph import Paragraph
        
        para = Paragraph(element, doc)
        text = para.text.strip()
        
        if not text and not self._has_image(element):
            return
        
        # Detect heading level from style
        style_name = para.style.name if para.style else ""
        heading_level = self._detect_heading_level(style_name, text)
        
        # Check for images in paragraph
        images_in_para = self._get_paragraph_images(element)
        
        # Detect alignment
        alignment = self._get_alignment(para)
        
        # Build content block
        block = {
            "type": "heading" if heading_level else "paragraph",
            "level": heading_level,
            "text": text,
            "alignment": alignment,
            "bold": self._is_bold(para),
            "italic": self._is_italic(para),
            "images": images_in_para,
        }
        
        # Track TOC entries
        if heading_level and heading_level <= 3:
            self.toc_entries.append({
                "level": heading_level,
                "text": text,
                "id": f"heading-{len(self.toc_entries)}"
            })
            block["id"] = f"heading-{len(self.toc_entries) - 1}"
            
            # Track chapters
            if heading_level == 1:
                self.chapter_count += 1
                block["chapter_num"] = self.chapter_count
        
        self.content_blocks.append(block)
    
    def _parse_table(self, element, doc: Document):
        """Parse a table element"""
        from docx.table import Table
        
        table = Table(element, doc)
        
        rows = []
        for row in table.rows:
            cells = []
            for cell in row.cells:
                cell_text = cell.text.strip()
                cells.append(cell_text)
            rows.append(cells)
        
        if rows:
            self.content_blocks.append({
                "type": "table",
                "rows": rows,
                "has_header": True,  # Assume first row is header
            })
    
    def _detect_heading_level(self, style_name: str, text: str) -> int:
        """Detect heading level from style or text patterns"""
        style_lower = style_name.lower()
        
        # Check explicit heading styles
        if 'heading 1' in style_lower or style_lower == 'title':
            return 1
        elif 'heading 2' in style_lower:
            return 2
        elif 'heading 3' in style_lower:
            return 3
        elif 'heading 4' in style_lower:
            return 4
        elif 'heading' in style_lower:
            return 2
        
        # Detect by text patterns
        text_lower = text.lower()
        
        # Chapter patterns
        if re.match(r'^chapter\s+\d+', text_lower) or re.match(r'^part\s+\d+', text_lower):
            return 1
        
        # Numbered section patterns (1.0, 2.0, etc.)
        if re.match(r'^\d+\.\d*\s+[A-Z]', text):
            if re.match(r'^\d+\.0?\s+', text):
                return 2
            elif re.match(r'^\d+\.\d+\s+', text):
                return 3
            elif re.match(r'^\d+\.\d+\.\d+\s+', text):
                return 4
        
        return 0
    
    def _has_image(self, element) -> bool:
        """Check if paragraph contains images"""
        return len(element.findall('.//' + qn('a:blip'))) > 0
    
    def _get_paragraph_images(self, element) -> List[str]:
        """Get image IDs from paragraph"""
        images = []
        for blip in element.findall('.//' + qn('a:blip')):
            embed = blip.get(qn('r:embed'))
            if embed and embed in self.images:
                images.append(self.images[embed])
        return images
    
    def _get_alignment(self, para) -> str:
        """Get paragraph alignment"""
        if para.alignment == WD_ALIGN_PARAGRAPH.CENTER:
            return "center"
        elif para.alignment == WD_ALIGN_PARAGRAPH.RIGHT:
            return "right"
        elif para.alignment == WD_ALIGN_PARAGRAPH.JUSTIFY:
            return "justify"
        return "left"
    
    def _is_bold(self, para) -> bool:
        """Check if paragraph is bold"""
        for run in para.runs:
            if run.bold:
                return True
        return False
    
    def _is_italic(self, para) -> bool:
        """Check if paragraph is italic"""
        for run in para.runs:
            if run.italic:
                return True
        return False
    
    def _generate_html(self) -> str:
        """Generate styled HTML from parsed content"""
        template = Template(self._get_html_template())
        
        return template.render(
            title=self.title,
            author=self.author,
            theme=self.theme,
            toc_entries=self.toc_entries if self.theme.include_toc else [],
            content_blocks=self.content_blocks,
            chapter_count=self.chapter_count,
        )
    
    def _get_html_template(self) -> str:
        """Get the HTML template for PDF generation"""
        return '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{ title }}</title>
    <style>
        /* Page Setup */
        @page {
            size: {{ theme.page_size }};
            margin: {{ theme.margin_top }} {{ theme.margin_right }} {{ theme.margin_bottom }} {{ theme.margin_left }};
            
            @top-center {
                content: "{{ title }}";
                font-family: {{ theme.body_font }};
                font-size: 9pt;
                color: {{ theme.secondary_color }};
            }
            
            @bottom-center {
                content: counter(page);
                font-family: {{ theme.body_font }};
                font-size: 10pt;
                color: {{ theme.text_color }};
            }
        }
        
        @page:first {
            @top-center { content: none; }
            @bottom-center { content: none; }
        }
        
        @page chapter {
            @top-center { content: none; }
        }
        
        /* Base Styles */
        * {
            box-sizing: border-box;
        }
        
        body {
            font-family: {{ theme.body_font }};
            font-size: {{ theme.body_font_size }};
            line-height: {{ theme.line_height }};
            color: {{ theme.text_color }};
            margin: 0;
            padding: 0;
        }
        
        /* Title Page */
        .title-page {
            page: chapter;
            page-break-after: always;
            text-align: center;
            padding-top: 30%;
        }
        
        .title-page h1 {
            font-family: {{ theme.heading_font }};
            font-size: 36pt;
            color: {{ theme.primary_color }};
            margin-bottom: 1em;
            line-height: 1.2;
        }
        
        .title-page .author {
            font-size: 18pt;
            color: {{ theme.secondary_color }};
            margin-top: 2em;
        }
        
        .title-page .date {
            font-size: 14pt;
            color: {{ theme.text_color }};
            margin-top: 1em;
        }
        
        /* Table of Contents */
        .toc {
            page-break-after: always;
        }
        
        .toc h2 {
            font-family: {{ theme.heading_font }};
            font-size: {{ theme.h2_size }};
            color: {{ theme.primary_color }};
            margin-bottom: 1.5em;
            text-align: center;
        }
        
        .toc-entry {
            display: flex;
            justify-content: space-between;
            margin: 0.5em 0;
            padding: 0.3em 0;
            border-bottom: 1px dotted #ccc;
        }
        
        .toc-entry.level-1 {
            font-weight: bold;
            font-size: 12pt;
            margin-top: 1em;
        }
        
        .toc-entry.level-2 {
            padding-left: 1.5em;
        }
        
        .toc-entry.level-3 {
            padding-left: 3em;
            font-size: 10pt;
        }
        
        .toc-entry a {
            color: {{ theme.text_color }};
            text-decoration: none;
        }
        
        /* Headings */
        h1 {
            font-family: {{ theme.heading_font }};
            font-size: {{ theme.h1_size }};
            color: {{ theme.primary_color }};
            margin-top: 0;
            margin-bottom: 0.8em;
            padding-bottom: 0.3em;
            border-bottom: 3px solid {{ theme.accent_color }};
            page-break-after: avoid;
        }
        
        h1.chapter {
            page: chapter;
            page-break-before: always;
            text-align: center;
            border-bottom: none;
            padding-top: 2em;
        }
        
        h1.chapter::before {
            content: "Chapter " attr(data-chapter);
            display: block;
            font-size: 14pt;
            color: {{ theme.accent_color }};
            text-transform: uppercase;
            letter-spacing: 3px;
            margin-bottom: 0.5em;
        }
        
        h2 {
            font-family: {{ theme.heading_font }};
            font-size: {{ theme.h2_size }};
            color: {{ theme.secondary_color }};
            margin-top: 1.5em;
            margin-bottom: 0.6em;
            padding-bottom: 0.2em;
            border-bottom: 2px solid {{ theme.light_bg }};
            page-break-after: avoid;
        }
        
        h3 {
            font-family: {{ theme.heading_font }};
            font-size: {{ theme.h3_size }};
            color: {{ theme.primary_color }};
            margin-top: 1.2em;
            margin-bottom: 0.5em;
            page-break-after: avoid;
        }
        
        h4 {
            font-family: {{ theme.heading_font }};
            font-size: {{ theme.h4_size }};
            color: {{ theme.secondary_color }};
            margin-top: 1em;
            margin-bottom: 0.4em;
            page-break-after: avoid;
        }
        
        /* Paragraphs */
        p {
            margin: {{ theme.paragraph_spacing }} 0;
            text-align: justify;
            orphans: 3;
            widows: 3;
        }
        
        p.center { text-align: center; }
        p.right { text-align: right; }
        p.left { text-align: left; }
        
        /* Images */
        .image-container {
            text-align: center;
            margin: 1.5em 0;
            page-break-inside: avoid;
        }
        
        .image-container img {
            max-width: 100%;
            max-height: 400px;
            height: auto;
            border: 1px solid #e2e8f0;
            border-radius: 4px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }
        
        .image-caption {
            font-size: 10pt;
            color: {{ theme.secondary_color }};
            font-style: italic;
            margin-top: 0.5em;
        }
        
        /* Tables */
        table {
            width: 100%;
            border-collapse: collapse;
            margin: 1.5em 0;
            font-size: 10pt;
            page-break-inside: avoid;
        }
        
        table thead {
            background: {{ theme.primary_color }};
            color: white;
        }
        
        table th {
            padding: 12px 10px;
            text-align: left;
            font-weight: bold;
            border: 1px solid {{ theme.primary_color }};
        }
        
        table td {
            padding: 10px;
            border: 1px solid #e2e8f0;
            vertical-align: top;
        }
        
        table tbody tr:nth-child(even) {
            background: {{ theme.light_bg }};
        }
        
        table tbody tr:hover {
            background: #edf2f7;
        }
        
        /* Lists */
        ul, ol {
            margin: 1em 0;
            padding-left: 2em;
        }
        
        li {
            margin: 0.4em 0;
        }
        
        /* Blockquotes */
        blockquote {
            margin: 1.5em 0;
            padding: 1em 1.5em;
            border-left: 4px solid {{ theme.accent_color }};
            background: {{ theme.light_bg }};
            font-style: italic;
        }
        
        /* Code */
        code {
            font-family: 'Consolas', 'Monaco', monospace;
            font-size: 0.9em;
            background: #f1f5f9;
            padding: 0.2em 0.4em;
            border-radius: 3px;
        }
        
        pre {
            background: #1e293b;
            color: #e2e8f0;
            padding: 1em;
            border-radius: 4px;
            overflow-x: auto;
            font-size: 10pt;
        }
        
        pre code {
            background: none;
            padding: 0;
        }
        
        /* Emphasis */
        strong, b { font-weight: bold; }
        em, i { font-style: italic; }
        
        /* Links */
        a {
            color: {{ theme.accent_color }};
            text-decoration: none;
        }
        
        a:hover {
            text-decoration: underline;
        }
        
        /* Utility */
        .page-break {
            page-break-before: always;
        }
        
        .no-break {
            page-break-inside: avoid;
        }
    </style>
</head>
<body>
    <!-- Title Page -->
    <div class="title-page">
        <h1>{{ title }}</h1>
        {% if author %}
        <div class="author">{{ author }}</div>
        {% endif %}
        <div class="date">{{ "now"|string }}</div>
    </div>
    
    <!-- Table of Contents -->
    {% if toc_entries %}
    <div class="toc">
        <h2>Table of Contents</h2>
        {% for entry in toc_entries %}
        <div class="toc-entry level-{{ entry.level }}">
            <a href="#{{ entry.id }}">{{ entry.text }}</a>
        </div>
        {% endfor %}
    </div>
    {% endif %}
    
    <!-- Content -->
    <div class="content">
        {% for block in content_blocks %}
            {% if block.type == "heading" %}
                {% if block.level == 1 %}
                    <h1 class="chapter" id="{{ block.id }}" data-chapter="{{ block.chapter_num }}">{{ block.text }}</h1>
                {% elif block.level == 2 %}
                    <h2 id="{{ block.id }}">{{ block.text }}</h2>
                {% elif block.level == 3 %}
                    <h3 id="{{ block.id }}">{{ block.text }}</h3>
                {% elif block.level == 4 %}
                    <h4>{{ block.text }}</h4>
                {% endif %}
                
            {% elif block.type == "paragraph" %}
                <p class="{{ block.alignment }}"{% if block.bold %} style="font-weight:bold"{% endif %}{% if block.italic %} style="font-style:italic"{% endif %}>{{ block.text }}</p>
                
                {% for img_src in block.images %}
                <div class="image-container">
                    <img src="{{ img_src }}" alt="Figure">
                </div>
                {% endfor %}
                
            {% elif block.type == "table" %}
                <table>
                    {% if block.has_header and block.rows %}
                    <thead>
                        <tr>
                            {% for cell in block.rows[0] %}
                            <th>{{ cell }}</th>
                            {% endfor %}
                        </tr>
                    </thead>
                    <tbody>
                        {% for row in block.rows[1:] %}
                        <tr>
                            {% for cell in row %}
                            <td>{{ cell }}</td>
                            {% endfor %}
                        </tr>
                        {% endfor %}
                    </tbody>
                    {% else %}
                    <tbody>
                        {% for row in block.rows %}
                        <tr>
                            {% for cell in row %}
                            <td>{{ cell }}</td>
                            {% endfor %}
                        </tr>
                        {% endfor %}
                    </tbody>
                    {% endif %}
                </table>
            {% endif %}
        {% endfor %}
    </div>
</body>
</html>'''
    
    def _html_to_pdf(self, html_content: str, output_path: Path):
        """Convert HTML to PDF using WeasyPrint"""
        font_config = FontConfiguration()
        
        html = HTML(string=html_content, base_url=str(self.docx_path.parent))
        html.write_pdf(
            str(output_path),
            font_config=font_config,
        )


def convert_docx_to_pdf(
    docx_path: str,
    output_path: Optional[str] = None,
    theme: str = "academic",
    title: Optional[str] = None,
    author: Optional[str] = None
) -> str:
    """
    Convenience function to convert DOCX to beautifully formatted PDF.
    
    Args:
        docx_path: Path to the input DOCX file
        output_path: Optional output PDF path
        theme: Theme name ("academic", "modern", "elegant", "professional", "textbook")
        title: Optional document title (auto-detected if not provided)
        author: Optional author name
        
    Returns:
        Path to the generated PDF
        
    Example:
        convert_docx_to_pdf("my_thesis.docx", theme="academic")
    """
    converter = DOCXToBeautifulPDF(
        docx_path=docx_path,
        theme=theme,
        title=title,
        author=author,
    )
    return converter.convert(output_path)


def list_themes():
    """Print available themes"""
    print("\n📚 Available Themes:\n")
    for name, config in THEMES.items():
        print(f"  • {name}")
        print(f"    Primary: {config.primary_color}, Font: {config.body_font[:30]}...")
        print()


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 2:
        print("""
╔══════════════════════════════════════════════════════════════════╗
║           DOCX to Beautiful PDF Converter                       ║
╠══════════════════════════════════════════════════════════════════╣
║  Transform your DOCX files into professionally designed PDFs    ║
║  without hiring a graphic designer!                              ║
╚══════════════════════════════════════════════════════════════════╝

Usage:
    python docx_to_pdf_converter.py <input.docx> [options]

Options:
    --theme <name>     Theme: academic, modern, elegant, professional, textbook
    --output <path>    Output PDF path
    --title <title>    Document title
    --author <name>    Author name

Examples:
    python docx_to_pdf_converter.py thesis.docx
    python docx_to_pdf_converter.py thesis.docx --theme elegant
    python docx_to_pdf_converter.py thesis.docx --theme textbook --title "My Book"

Available Themes:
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
    
    # Convert
    try:
        result = convert_docx_to_pdf(
            docx_path=docx_path,
            output_path=output,
            theme=theme,
            title=title,
            author=author,
        )
        print(f"\n🎉 Success! Your beautifully formatted PDF is ready at:\n   {result}")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
