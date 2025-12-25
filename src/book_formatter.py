"""
Professional Book Formatter - Create beautifully designed PDF books
Features: Drop caps, color schemes, sidebars, pull quotes, chapter openers
Uses WeasyPrint for HTML → PDF conversion with full CSS control
"""
import os
import re
from typing import Optional, Dict, List, Tuple
from dataclasses import dataclass
from enum import Enum


class BookTheme(Enum):
    """Available book design themes"""
    ACADEMIC = "academic"      # Traditional academic look
    MODERN = "modern"          # Clean, contemporary design
    CLASSIC = "classic"        # Traditional book styling
    PROFESSIONAL = "professional"  # Corporate/business style
    VIBRANT = "vibrant"        # Colorful, engaging design


@dataclass
class ThemeColors:
    """Color scheme for a book theme"""
    primary: str          # Main accent color (headers, drop caps)
    secondary: str        # Secondary accent (subheaders, lines)
    accent: str           # Highlight color (callouts, tips)
    text: str             # Body text color
    background: str       # Page background
    sidebar_bg: str       # Sidebar/callout background
    chapter_bg: str       # Chapter opener background


# Pre-defined color schemes
THEME_COLORS = {
    BookTheme.ACADEMIC: ThemeColors(
        primary="#1a365d",      # Dark blue
        secondary="#2c5282",    # Medium blue
        accent="#c53030",       # Red accent
        text="#1a202c",         # Near black
        background="#ffffff",   # White
        sidebar_bg="#ebf8ff",   # Light blue
        chapter_bg="#1a365d"    # Dark blue
    ),
    BookTheme.MODERN: ThemeColors(
        primary="#2d3748",      # Charcoal
        secondary="#4a5568",    # Gray
        accent="#38a169",       # Green accent
        text="#1a202c",         # Near black
        background="#ffffff",   # White
        sidebar_bg="#f0fff4",   # Light green
        chapter_bg="#2d3748"    # Charcoal
    ),
    BookTheme.CLASSIC: ThemeColors(
        primary="#744210",      # Brown
        secondary="#975a16",    # Gold brown
        accent="#c05621",       # Orange accent
        text="#1a202c",         # Near black
        background="#fffef5",   # Cream
        sidebar_bg="#fefcbf",   # Light yellow
        chapter_bg="#744210"    # Brown
    ),
    BookTheme.PROFESSIONAL: ThemeColors(
        primary="#1a202c",      # Near black
        secondary="#4a5568",    # Gray
        accent="#3182ce",       # Blue accent
        text="#1a202c",         # Near black
        background="#ffffff",   # White
        sidebar_bg="#e2e8f0",   # Light gray
        chapter_bg="#1a202c"    # Near black
    ),
    BookTheme.VIBRANT: ThemeColors(
        primary="#6b46c1",      # Purple
        secondary="#805ad5",    # Light purple
        accent="#ed8936",       # Orange accent
        text="#1a202c",         # Near black
        background="#ffffff",   # White
        sidebar_bg="#faf5ff",   # Light purple
        chapter_bg="#6b46c1"    # Purple
    ),
}


class ProfessionalBookFormatter:
    """
    Creates professionally designed books with:
    - Drop caps
    - Color-coded sections
    - Pull quotes
    - Sidebars and callouts
    - Chapter openers
    - Running headers/footers
    - Professional typography
    """
    
    def __init__(
        self,
        theme: BookTheme = BookTheme.ACADEMIC,
        book_title: str = "Untitled",
        author: str = "Unknown Author",
        enable_drop_caps: bool = True,
        enable_pull_quotes: bool = True,
        page_size: str = "A4"
    ):
        self.theme = theme
        self.colors = THEME_COLORS[theme]
        self.book_title = book_title
        self.author = author
        self.enable_drop_caps = enable_drop_caps
        self.enable_pull_quotes = enable_pull_quotes
        self.page_size = page_size
    
    def _get_css(self) -> str:
        """Generate CSS for the book design"""
        colors = self.colors
        
        return f'''
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;700&family=Source+Sans+Pro:wght@400;600&display=swap');

@page {{
    size: {self.page_size};
    margin: 2.5cm 2cm 2.5cm 2.5cm;
    
    @top-center {{
        content: string(chapter-title);
        font-family: 'Source Sans Pro', sans-serif;
        font-size: 10pt;
        color: {colors.secondary};
    }}
    
    @bottom-center {{
        content: counter(page);
        font-family: 'Source Sans Pro', sans-serif;
        font-size: 10pt;
        color: {colors.secondary};
    }}
}}

@page:first {{
    @top-center {{ content: none; }}
}}

@page chapter {{
    @top-center {{ content: none; }}
}}

/* Base Typography */
body {{
    font-family: 'Times New Roman', Georgia, serif;
    font-size: 12pt;
    line-height: 1.6;
    color: {colors.text};
    background-color: {colors.background};
    text-align: justify;
    hyphens: auto;
}}

/* Chapter Title Styling */
.chapter-opener {{
    page: chapter;
    page-break-before: always;
    margin-bottom: 3cm;
    position: relative;
}}

.chapter-number {{
    font-family: 'Playfair Display', serif;
    font-size: 14pt;
    font-weight: 400;
    color: {colors.secondary};
    text-transform: uppercase;
    letter-spacing: 3px;
    margin-bottom: 0.5cm;
}}

.chapter-title {{
    string-set: chapter-title content();
    font-family: 'Playfair Display', serif;
    font-size: 32pt;
    font-weight: 700;
    color: {colors.primary};
    margin-bottom: 1cm;
    line-height: 1.2;
    border-bottom: 3px solid {colors.primary};
    padding-bottom: 0.5cm;
}}

/* Section Headings */
h2 {{
    font-family: 'Playfair Display', serif;
    font-size: 18pt;
    font-weight: 700;
    color: {colors.primary};
    margin-top: 1.5cm;
    margin-bottom: 0.5cm;
    border-left: 4px solid {colors.accent};
    padding-left: 0.5cm;
}}

h3 {{
    font-family: 'Source Sans Pro', sans-serif;
    font-size: 14pt;
    font-weight: 600;
    color: {colors.secondary};
    margin-top: 1cm;
    margin-bottom: 0.3cm;
}}

h4 {{
    font-family: 'Source Sans Pro', sans-serif;
    font-size: 12pt;
    font-weight: 600;
    color: {colors.text};
    margin-top: 0.8cm;
    margin-bottom: 0.2cm;
    font-style: italic;
}}

/* Drop Caps */
.drop-cap {{
    float: left;
    font-family: 'Playfair Display', serif;
    font-size: 4.5em;
    line-height: 0.8;
    padding-right: 0.1em;
    color: {colors.primary};
    font-weight: 700;
}}

.drop-cap-paragraph {{
    text-indent: 0 !important;
}}

/* Regular Paragraphs */
p {{
    text-indent: 1.5em;
    margin-bottom: 0.3cm;
}}

p:first-of-type,
h2 + p,
h3 + p,
h4 + p {{
    text-indent: 0;
}}

/* Pull Quotes */
.pull-quote {{
    font-family: 'Playfair Display', serif;
    font-size: 16pt;
    font-style: italic;
    color: {colors.primary};
    border-left: 4px solid {colors.accent};
    border-right: 4px solid {colors.accent};
    padding: 1cm 1.5cm;
    margin: 1cm 0;
    text-align: center;
    background-color: {colors.sidebar_bg};
}}

.pull-quote::before {{
    content: '"';
    font-size: 3em;
    color: {colors.accent};
    line-height: 0;
    vertical-align: -0.4em;
}}

/* Sidebars & Callouts */
.sidebar {{
    background-color: {colors.sidebar_bg};
    border-left: 5px solid {colors.accent};
    padding: 1cm;
    margin: 1cm 0;
    page-break-inside: avoid;
}}

.sidebar-title {{
    font-family: 'Source Sans Pro', sans-serif;
    font-weight: 600;
    font-size: 12pt;
    color: {colors.primary};
    margin-bottom: 0.5cm;
    text-transform: uppercase;
    letter-spacing: 1px;
}}

.tip-box {{
    background-color: #e6fffa;
    border: 1px solid #38b2ac;
    border-radius: 5px;
    padding: 0.8cm;
    margin: 0.8cm 0;
}}

.tip-box::before {{
    content: "💡 TIP";
    font-family: 'Source Sans Pro', sans-serif;
    font-weight: 600;
    color: #234e52;
    display: block;
    margin-bottom: 0.3cm;
}}

.warning-box {{
    background-color: #fff5f5;
    border: 1px solid #fc8181;
    border-radius: 5px;
    padding: 0.8cm;
    margin: 0.8cm 0;
}}

.warning-box::before {{
    content: "⚠️ IMPORTANT";
    font-family: 'Source Sans Pro', sans-serif;
    font-weight: 600;
    color: #c53030;
    display: block;
    margin-bottom: 0.3cm;
}}

.example-box {{
    background-color: #fffff0;
    border: 1px solid #ecc94b;
    border-radius: 5px;
    padding: 0.8cm;
    margin: 0.8cm 0;
}}

.example-box::before {{
    content: "📝 EXAMPLE";
    font-family: 'Source Sans Pro', sans-serif;
    font-weight: 600;
    color: #744210;
    display: block;
    margin-bottom: 0.3cm;
}}

/* Tables */
table {{
    width: 100%;
    border-collapse: collapse;
    margin: 1cm 0;
    font-size: 11pt;
}}

table caption {{
    font-family: 'Source Sans Pro', sans-serif;
    font-weight: 600;
    font-size: 10pt;
    color: {colors.secondary};
    margin-bottom: 0.3cm;
    text-align: left;
}}

th {{
    background-color: {colors.primary};
    color: white;
    font-family: 'Source Sans Pro', sans-serif;
    font-weight: 600;
    padding: 0.4cm 0.3cm;
    text-align: left;
}}

td {{
    padding: 0.3cm;
    border-bottom: 1px solid #e2e8f0;
}}

tr:nth-child(even) {{
    background-color: #f7fafc;
}}

/* Images & Figures */
figure {{
    margin: 1cm 0;
    text-align: center;
    page-break-inside: avoid;
}}

figure img {{
    max-width: 100%;
    height: auto;
    border: 1px solid #e2e8f0;
    box-shadow: 0 2px 4px rgba(0,0,0,0.1);
}}

figcaption {{
    font-family: 'Source Sans Pro', sans-serif;
    font-size: 10pt;
    font-style: italic;
    color: {colors.secondary};
    margin-top: 0.3cm;
}}

/* Lists */
ul, ol {{
    margin: 0.5cm 0 0.5cm 1cm;
}}

li {{
    margin-bottom: 0.2cm;
}}

/* Code and Diagrams */
pre {{
    font-family: 'Courier New', monospace;
    font-size: 10pt;
    background-color: #f7fafc;
    border: 1px solid #e2e8f0;
    padding: 0.5cm;
    overflow-x: auto;
    margin: 0.5cm 0;
}}

code {{
    font-family: 'Courier New', monospace;
    font-size: 10pt;
    background-color: #edf2f7;
    padding: 0.1cm 0.2cm;
    border-radius: 3px;
}}

/* Horizontal Rule - Decorative */
hr {{
    border: none;
    height: 1px;
    background: linear-gradient(to right, transparent, {colors.secondary}, transparent);
    margin: 1.5cm 2cm;
}}

/* Footnotes */
.footnote {{
    font-size: 9pt;
    color: {colors.secondary};
}}

/* Print optimizations */
@media print {{
    body {{
        orphans: 3;
        widows: 3;
    }}
    
    h2, h3, h4 {{
        page-break-after: avoid;
    }}
    
    figure, table, .sidebar {{
        page-break-inside: avoid;
    }}
}}
'''
    
    def _apply_drop_cap(self, paragraph: str) -> str:
        """Apply drop cap to the first letter of a paragraph"""
        if not self.enable_drop_caps or len(paragraph.strip()) < 10:
            return paragraph
        
        # Find first letter
        match = re.match(r'^(\s*)([A-Z])(.*)', paragraph)
        if match:
            space, first_letter, rest = match.groups()
            return f'{space}<span class="drop-cap">{first_letter}</span>{rest}'
        
        return paragraph
    
    def _convert_markdown_to_html(self, markdown_content: str) -> str:
        """Convert markdown to styled HTML"""
        lines = markdown_content.split('\n')
        html_parts = []
        in_code_block = False
        in_table = False
        table_rows = []
        chapter_num = 0
        first_paragraph_in_section = True
        
        i = 0
        while i < len(lines):
            line = lines[i]
            
            # Code blocks
            if line.strip().startswith('```'):
                if in_code_block:
                    html_parts.append('</pre>')
                    in_code_block = False
                else:
                    html_parts.append('<pre>')
                    in_code_block = True
                i += 1
                continue
            
            if in_code_block:
                html_parts.append(self._escape_html(line))
                html_parts.append('\n')
                i += 1
                continue
            
            # Tables
            if line.strip().startswith('|'):
                if not in_table:
                    in_table = True
                    table_rows = []
                table_rows.append(line)
                i += 1
                continue
            elif in_table:
                html_parts.append(self._convert_table(table_rows))
                in_table = False
                table_rows = []
            
            # Chapter headings (# )
            if line.startswith('# '):
                chapter_num += 1
                title = line[2:].strip()
                html_parts.append(f'''
<div class="chapter-opener">
    <div class="chapter-number">Chapter {chapter_num}</div>
    <h1 class="chapter-title">{title}</h1>
</div>
''')
                first_paragraph_in_section = True
                i += 1
                continue
            
            # Section headings
            if line.startswith('## '):
                html_parts.append(f'<h2>{line[3:].strip()}</h2>')
                first_paragraph_in_section = True
                i += 1
                continue
            
            if line.startswith('### '):
                html_parts.append(f'<h3>{line[4:].strip()}</h3>')
                first_paragraph_in_section = True
                i += 1
                continue
            
            if line.startswith('#### '):
                html_parts.append(f'<h4>{line[5:].strip()}</h4>')
                i += 1
                continue
            
            # Horizontal rules
            if line.strip() == '---':
                html_parts.append('<hr>')
                i += 1
                continue
            
            # Image placeholders
            if '[IMAGE:' in line:
                match = re.search(r'\[IMAGE:\s*([^\]]+)\]', line)
                if match:
                    desc = match.group(1).strip()
                    html_parts.append(f'''
<figure>
    <img src="placeholder.jpg" alt="{desc}">
    <figcaption>Figure: {desc}</figcaption>
</figure>
''')
                i += 1
                continue
            
            # Pull quotes (lines starting with >)
            if line.strip().startswith('>'):
                quote_text = line.strip()[1:].strip()
                html_parts.append(f'<div class="pull-quote">{quote_text}</div>')
                i += 1
                continue
            
            # Tip boxes [TIP: ...]
            if '[TIP:' in line:
                match = re.search(r'\[TIP:\s*([^\]]+)\]', line)
                if match:
                    tip_text = match.group(1).strip()
                    html_parts.append(f'<div class="tip-box">{tip_text}</div>')
                i += 1
                continue
            
            # Warning boxes [WARNING: ...]
            if '[WARNING:' in line:
                match = re.search(r'\[WARNING:\s*([^\]]+)\]', line)
                if match:
                    warning_text = match.group(1).strip()
                    html_parts.append(f'<div class="warning-box">{warning_text}</div>')
                i += 1
                continue
            
            # Example boxes [EXAMPLE: ...]
            if '[EXAMPLE:' in line:
                match = re.search(r'\[EXAMPLE:\s*([^\]]+)\]', line)
                if match:
                    example_text = match.group(1).strip()
                    html_parts.append(f'<div class="example-box">{example_text}</div>')
                i += 1
                continue
            
            # Regular paragraphs
            if line.strip():
                # Apply inline formatting
                formatted = self._apply_inline_formatting(line.strip())
                
                # Apply drop cap to first paragraph after heading
                if first_paragraph_in_section:
                    formatted = self._apply_drop_cap(formatted)
                    html_parts.append(f'<p class="drop-cap-paragraph">{formatted}</p>')
                    first_paragraph_in_section = False
                else:
                    html_parts.append(f'<p>{formatted}</p>')
            
            i += 1
        
        # Close any open table
        if in_table:
            html_parts.append(self._convert_table(table_rows))
        
        return '\n'.join(html_parts)
    
    def _convert_table(self, rows: List[str]) -> str:
        """Convert markdown table to HTML"""
        if len(rows) < 2:
            return ''
        
        html = ['<table>']
        
        for i, row in enumerate(rows):
            # Skip separator row
            if set(row.replace('|', '').replace('-', '').replace(':', '').strip()) == set():
                continue
            
            cells = [c.strip() for c in row.strip().split('|')[1:-1]]
            
            if i == 0:
                html.append('<thead><tr>')
                for cell in cells:
                    html.append(f'<th>{self._apply_inline_formatting(cell)}</th>')
                html.append('</tr></thead>')
                html.append('<tbody>')
            else:
                html.append('<tr>')
                for cell in cells:
                    html.append(f'<td>{self._apply_inline_formatting(cell)}</td>')
                html.append('</tr>')
        
        html.append('</tbody></table>')
        return '\n'.join(html)
    
    def _apply_inline_formatting(self, text: str) -> str:
        """Apply bold, italic, code formatting"""
        # Bold **text**
        text = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', text)
        # Italic *text*
        text = re.sub(r'\*(.+?)\*', r'<em>\1</em>', text)
        # Code `text`
        text = re.sub(r'`(.+?)`', r'<code>\1</code>', text)
        
        return text
    
    def _escape_html(self, text: str) -> str:
        """Escape HTML special characters"""
        return text.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    
    def generate_html(self, markdown_content: str) -> str:
        """Generate complete HTML document"""
        body_content = self._convert_markdown_to_html(markdown_content)
        
        return f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{self.book_title}</title>
    <style>
{self._get_css()}
    </style>
</head>
<body>
{body_content}
</body>
</html>
'''
    
    def convert_to_pdf(self, markdown_file: str, output_file: str = None) -> Optional[str]:
        """
        Convert markdown to professionally designed PDF.
        
        Requires: pip install weasyprint
        """
        if output_file is None:
            output_file = markdown_file.replace('.md', '_book.pdf')
        
        # Read markdown
        with open(markdown_file, 'r', encoding='utf-8') as f:
            markdown_content = f.read()
        
        # Generate HTML
        html_content = self.generate_html(markdown_content)
        
        # Save HTML for debugging
        html_file = markdown_file.replace('.md', '_book.html')
        with open(html_file, 'w', encoding='utf-8') as f:
            f.write(html_content)
        print(f"📄 HTML saved: {html_file}")
        
        # Convert to PDF using WeasyPrint
        try:
            from weasyprint import HTML, CSS
            
            HTML(string=html_content).write_pdf(output_file)
            print(f"📚 PDF book created: {output_file}")
            return output_file
            
        except ImportError:
            print("⚠️  WeasyPrint not installed. Install with:")
            print("    pip install weasyprint")
            print("    # On Ubuntu also: sudo apt install libpango-1.0-0 libharfbuzz0b libpangoft2-1.0-0")
            print(f"\n📄 HTML file ready: {html_file}")
            print("   Open in browser and print to PDF, or install WeasyPrint for automatic conversion.")
            return html_file
        
        except Exception as e:
            print(f"❌ PDF generation failed: {e}")
            return html_file
    
    def convert_to_html(self, markdown_file: str, output_file: str = None) -> str:
        """Convert markdown to styled HTML (always works)"""
        if output_file is None:
            output_file = markdown_file.replace('.md', '_book.html')
        
        with open(markdown_file, 'r', encoding='utf-8') as f:
            markdown_content = f.read()
        
        html_content = self.generate_html(markdown_content)
        
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        print(f"📄 HTML book created: {output_file}")
        return output_file


def format_book(
    markdown_file: str,
    theme: str = "academic",
    output_format: str = "pdf",
    book_title: str = None,
    author: str = None
) -> str:
    """
    Format a markdown file into a professional book.
    
    Args:
        markdown_file: Path to markdown file
        theme: "academic", "modern", "classic", "professional", "vibrant"
        output_format: "pdf" or "html"
        book_title: Title for the book
        author: Author name
    
    Returns:
        Path to generated file
    """
    # Map theme string to enum
    theme_map = {
        "academic": BookTheme.ACADEMIC,
        "modern": BookTheme.MODERN,
        "classic": BookTheme.CLASSIC,
        "professional": BookTheme.PROFESSIONAL,
        "vibrant": BookTheme.VIBRANT
    }
    
    book_theme = theme_map.get(theme.lower(), BookTheme.ACADEMIC)
    
    # Extract title from filename if not provided
    if book_title is None:
        book_title = os.path.basename(markdown_file).replace('.md', '').replace('_', ' ').title()
    
    if author is None:
        author = "Unknown Author"
    
    formatter = ProfessionalBookFormatter(
        theme=book_theme,
        book_title=book_title,
        author=author
    )
    
    if output_format.lower() == "pdf":
        return formatter.convert_to_pdf(markdown_file)
    else:
        return formatter.convert_to_html(markdown_file)


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1:
        md_file = sys.argv[1]
        theme = sys.argv[2] if len(sys.argv) > 2 else "academic"
        
        print(f"\n📚 Professional Book Formatter")
        print(f"   Theme: {theme}")
        print(f"   Input: {md_file}\n")
        
        result = format_book(md_file, theme=theme)
        print(f"\n✅ Done! Output: {result}")
    else:
        print("Usage: python3 -m src.book_formatter <markdown_file> [theme]")
        print("\nThemes: academic, modern, classic, professional, vibrant")
        print("\nExample:")
        print("  python3 -m src.book_formatter output/Section_1.md modern")
