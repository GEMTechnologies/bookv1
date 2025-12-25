"""
Professional DOCX Generator - Create beautifully formatted Word documents
Formatting: Times New Roman, 12pt, 1.5 spacing, A4, proper headers, bold/italic

"""
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.style import WD_STYLE_TYPE
import re
import os

# Import image service
try:
    from src.image_service import ImageService
    IMAGE_SERVICE_AVAILABLE = True
except ImportError:
    IMAGE_SERVICE_AVAILABLE = False


class ProfessionalDocxGenerator:
    def __init__(self, enable_images: bool = True):
        self.doc = Document()
        self._setup_document_formatting()
        self.enable_images = enable_images and IMAGE_SERVICE_AVAILABLE
        self.image_service = None
        
        if self.enable_images:
            try:
                self.image_service = ImageService()
                print("📷 Image embedding enabled")
            except Exception as e:
                print(f"⚠️ Image service unavailable: {e}")
                self.enable_images = False
    
    def _setup_document_formatting(self):
        """Set up professional document formatting."""
        # Page setup - A4
        section = self.doc.sections[0]
        section.page_height = Inches(11.69)  # A4 height
        section.page_width = Inches(8.27)    # A4 width
        section.top_margin = Inches(1)
        section.bottom_margin = Inches(1)
        section.left_margin = Inches(1)
        section.right_margin = Inches(1)
        
        # Default style - Times New Roman, 12pt, 1.5 spacing, Justified
        style = self.doc.styles['Normal']
        font = style.font
        font.name = 'Times New Roman'
        font.size = Pt(12)
        
        paragraph_format = style.paragraph_format
        paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
        paragraph_format.space_after = Pt(6)
        paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        
        # Heading 1 style
        h1_style = self.doc.styles['Heading 1']
        h1_font = h1_style.font
        h1_font.name = 'Times New Roman'
        h1_font.size = Pt(18)
        h1_font.bold = True
        h1_font.color.rgb = RGBColor(0, 0, 0)
        
        # Heading 2 style
        h2_style = self.doc.styles['Heading 2']
        h2_font = h2_style.font
        h2_font.name = 'Times New Roman'
        h2_font.size = Pt(16)
        h2_font.bold = True
        
        # Heading 3 style
        h3_style = self.doc.styles['Heading 3']
        h3_font = h3_style.font
        h3_font.name = 'Times New Roman'
        h3_font.size = Pt(14)
        h3_font.bold = True
        
        # Heading 4 style
        h4_style = self.doc.styles['Heading 4']
        h4_font = h4_style.font
        h4_font.name = 'Times New Roman'
        h4_font.size = Pt(12)
        h4_font.bold = True

    def _add_image(self, description: str, caption: str = None) -> bool:
        """
        Add an image to the document by fetching from image services.
        
        Args:
            description: Image description for search
            caption: Optional caption text
        
        Returns:
            True if image was added, False if failed
        """
        if not self.enable_images or not self.image_service:
            return False
        
        try:
            # Search for and download image
            image_path = self.image_service.get_image(description)
            
            if image_path and os.path.exists(image_path):
                # Add the image
                self.doc.add_picture(image_path, width=Inches(5.5))
                
                # Center the image
                last_paragraph = self.doc.paragraphs[-1]
                last_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
                
                # Add caption if provided
                if caption:
                    cap_para = self.doc.add_paragraph()
                    cap_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    run = cap_para.add_run(caption)
                    run.italic = True
                    run.font.size = Pt(10)
                
                self.doc.add_paragraph()  # Spacing after image
                return True
            
        except Exception as e:
            print(f"      ⚠️ Failed to add image: {e}")
        
        return False

    def _handle_image_placeholder(self, line: str) -> bool:
        """
        Check if line contains [IMAGE: description] and handle it.
        
        Returns:
            True if line was an image placeholder (handled), False otherwise
        """
        # Pattern: [IMAGE: description]
        pattern = r'\[IMAGE:\s*([^\]]+)\]'
        match = re.search(pattern, line)
        
        if match:
            description = match.group(1).strip()
            
            # Try to fetch and embed real image
            if self._add_image(description, f"Figure: {description}"):
                return True
            
            # Fallback: Add placeholder text
            p = self.doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = p.add_run(f"[IMAGE: {description}]")
            run.italic = True
            run.font.color.rgb = RGBColor(128, 128, 128)
            self.doc.add_paragraph()
            return True
        
        return False

    def _add_word_table(self, table_lines):
        """Parse markdown table and add to Word document."""
        # Parse rows
        rows = []
        for line in table_lines:
            # Remove outer pipes and split
            content = line.strip().strip('|')
            cells = [c.strip() for c in content.split('|')]
            rows.append(cells)
        
        if not rows:
            return

        # Filter out separator line (e.g. ---|---|---)
        data_rows = []
        for row in rows:
            is_separator = True
            for cell in row:
                if not set(cell).issubset(set('-: ')):
                    is_separator = False
                    break
            if not is_separator:
                data_rows.append(row)
        
        if not data_rows:
            return
            
        # Create table
        num_cols = max(len(r) for r in data_rows)
        table = self.doc.add_table(rows=len(data_rows), cols=num_cols)
        table.style = 'Table Grid'
        
        # Populate cells
        for r_idx, row_data in enumerate(data_rows):
            row = table.rows[r_idx]
            for c_idx, cell_text in enumerate(row_data):
                if c_idx < len(row.cells):
                    cell = row.cells[c_idx]
                    p = cell.paragraphs[0]
                    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                    self._add_formatted_text(p, cell_text)
                    
                    # Bold header row
                    if r_idx == 0:
                        for run in p.runs:
                            run.bold = True
        
        self.doc.add_paragraph()  # Spacing after table
    
    def convert_markdown_to_docx(self, md_file: str, output_file: str = None):
        """
        Convert markdown file to professionally formatted DOCX.
        
        Args:
            md_file: Path to markdown file
            output_file: Output DOCX path (optional)
        """
        if output_file is None:
            output_file = md_file.replace('.md', '.docx')
        
        with open(md_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Process line by line
        lines = content.split('\n')
        i = 0
        
        while i < len(lines):
            line = lines[i]
            
            # Skip metadata lines
            if line.startswith('*Generation') or line.startswith('*Total words'):
                i += 1
                continue
            
            # Horizontal rules
            if line.strip() == '---':
                self.doc.add_paragraph()  # Just add space
                i += 1
                continue
            
            # Headings
            if line.startswith('# '):
                self.doc.add_heading(line[2:], level=1)
                i += 1
                continue
            
            elif line.startswith('## '):
                self.doc.add_heading(line[3:], level=2)
                i += 1
                continue
            
            elif line.startswith('### '):
                self.doc.add_heading(line[4:], level=3)
                i += 1
                continue
            
            elif line.startswith('#### '):
                self.doc.add_heading(line[5:], level=4)
                i += 1
                continue
            
            # Code blocks (ASCII diagrams OR Tables wrapped in code blocks)
            elif line.strip().startswith('```'):
                # Collect code block
                code_lines = []
                i += 1
                while i < len(lines) and not lines[i].strip().startswith('```'):
                    code_lines.append(lines[i])
                    i += 1
                
                if not code_lines:
                    i += 1
                    continue

                # Check if this is actually a table wrapped in code block
                # Look for table structure: | ... | ... |
                is_table = False
                table_start_idx = -1
                
                for idx, cl in enumerate(code_lines):
                    if cl.strip().startswith('|') and '|' in cl.strip()[1:]:
                        # Check for separator line in next line
                        if idx + 1 < len(code_lines):
                            next_line = code_lines[idx+1].strip()
                            if next_line.startswith('|') and set(next_line.replace('|', '').strip()).issubset(set('-: ')):
                                is_table = True
                                table_start_idx = idx
                                break
                
                if is_table:
                    # It's a table!
                    # Print any text before the table (e.g. "Table X.Y: Title")
                    pre_table_text = code_lines[:table_start_idx]
                    for pt in pre_table_text:
                        if pt.strip():
                            p = self.doc.add_paragraph()
                            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                            self._add_formatted_text(p, pt)
                    
                    # Extract table lines
                    table_content = []
                    for cl in code_lines[table_start_idx:]:
                        if cl.strip().startswith('|'):
                            table_content.append(cl)
                    
                    if table_content:
                        self._add_word_table(table_content)
                        
                    # Print any text after table
                    # (Simple heuristic: usually none in this context, but safe to ignore for now)
                
                else:
                    # It's a regular code block (ASCII diagram)
                    p = self.doc.add_paragraph()
                    p.paragraph_format.left_indent = Inches(0.5)
                    run = p.add_run('\n'.join(code_lines))
                    run.font.name = 'Courier New'
                    run.font.size = Pt(10)
                
                i += 1
                continue
            
            # Tables (Markdown style)
            elif line.strip().startswith('|'):
                # Collect table lines
                table_lines = []
                while i < len(lines) and lines[i].strip().startswith('|'):
                    table_lines.append(lines[i])
                    i += 1
                
                if table_lines:
                    self._add_word_table(table_lines)
                continue
            
            # Image placeholders [IMAGE: description]
            elif '[IMAGE:' in line:
                self._handle_image_placeholder(line)
                i += 1
                continue
            
            # Regular paragraphs
            elif line.strip():
                # Check for inline image placeholder
                if '[IMAGE:' in line:
                    self._handle_image_placeholder(line)
                    i += 1
                    continue
                
                # Process inline formatting
                p = self.doc.add_paragraph()
                p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                self._add_formatted_text(p, line)
                i += 1
                continue
            
            # Empty lines
            else:
                i += 1
                continue
        
        # Save
        self.doc.save(output_file)
        return output_file
    
    def _add_formatted_text(self, paragraph, text):
        """Add text with bold, italic, and other formatting."""
        # Pattern for bold, italic, code
        # **bold**, *italic*, `code`
        
        parts = []
        current = ""
        i = 0
        
        while i < len(text):
            # Bold **text**
            if text[i:i+2] == '**':
                if current:
                    parts.append(('normal', current))
                    current = ""
                
                # Find closing **
                j = text.find('**', i+2)
                if j != -1:
                    parts.append(('bold', text[i+2:j]))
                    i = j + 2
                else:
                    current += text[i]
                    i += 1
            
            # Italic *text* (but not **)
            elif text[i] == '*' and (i == 0 or text[i-1] != '*') and (i+1 >= len(text) or text[i+1] != '*'):
                if current:
                    parts.append(('normal', current))
                    current = ""
                
                # Find closing *
                j = i + 1
                while j < len(text) and text[j] != '*':
                    j += 1
                
                if j < len(text):
                    parts.append(('italic', text[i+1:j]))
                    i = j + 1
                else:
                    current += text[i]
                    i += 1
            
            # Code `text`
            elif text[i] == '`':
                if current:
                    parts.append(('normal', current))
                    current = ""
                
                # Find closing `
                j = text.find('`', i+1)
                if j != -1:
                    parts.append(('code', text[i+1:j]))
                    i = j + 1
                else:
                    current += text[i]
                    i += 1
            
            else:
                current += text[i]
                i += 1
        
        if current:
            parts.append(('normal', current))
        
        # Add runs with formatting
        for fmt, txt in parts:
            run = paragraph.add_run(txt)
            
            if fmt == 'bold':
                run.bold = True
            elif fmt == 'italic':
                run.italic = True
            elif fmt == 'code':
                run.font.name = 'Courier New'
                run.font.size = Pt(11)

def auto_convert_to_docx(md_file: str, enable_images: bool = True) -> str:
    """
    Automatically convert markdown to DOCX with professional formatting.
    
    Args:
        md_file: Path to markdown file
        enable_images: If True, fetch real images for [IMAGE: ...] placeholders
    
    Returns:
        Path to generated DOCX file
    """
    try:
        generator = ProfessionalDocxGenerator(enable_images=enable_images)
        docx_file = generator.convert_markdown_to_docx(md_file)
        print(f"✅ Created DOCX: {docx_file}")
        return docx_file
    except Exception as e:
        print(f"❌ DOCX conversion failed: {e}")
        return None

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        enable_imgs = "--no-images" not in sys.argv
        auto_convert_to_docx(sys.argv[1], enable_images=enable_imgs)
    else:
        print("Usage: python3 -m src.docx_generator <markdown_file> [--no-images]")
