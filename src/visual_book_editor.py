"""
Visual Book Editor
==================
A web-based WYSIWYG editor for DOCX files that allows:
- Visual editing of text, images, tables
- Formatting with styles
- Page-by-page design
- Export to PDF

Uses CKEditor 5 for rich text editing and WeasyPrint for PDF export.
"""

import os
import re
import base64
import json
import tempfile
from pathlib import Path
from typing import Optional, Dict, List, Any
from datetime import datetime
from io import BytesIO

from flask import Flask, render_template_string, request, send_file, jsonify, session
from werkzeug.utils import secure_filename

try:
    from docx import Document
    from docx.shared import Inches, Pt
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.oxml.ns import qn
    HAS_DOCX = True
except ImportError:
    HAS_DOCX = False

try:
    from weasyprint import HTML, CSS
    HAS_WEASYPRINT = True
except ImportError:
    HAS_WEASYPRINT = False

app = Flask(__name__)
app.secret_key = 'book-editor-secret-key-change-in-production'
app.config['MAX_CONTENT_LENGTH'] = 500 * 1024 * 1024  # 500 MB
app.config['UPLOAD_FOLDER'] = tempfile.mkdtemp()
app.config['DATA_FOLDER'] = os.path.join(os.path.dirname(__file__), '..', 'editor_data')

# Ensure data folder exists
os.makedirs(app.config['DATA_FOLDER'], exist_ok=True)

# Store documents in files instead of session
def save_document_data(doc_id: str, data: Dict):
    """Save document data to file"""
    filepath = os.path.join(app.config['DATA_FOLDER'], f"{doc_id}.json")
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f)

def load_document_data(doc_id: str) -> Optional[Dict]:
    """Load document data from file"""
    filepath = os.path.join(app.config['DATA_FOLDER'], f"{doc_id}.json")
    if os.path.exists(filepath):
        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)
    return None

def get_current_doc_id() -> Optional[str]:
    """Get current document ID from session"""
    return session.get('doc_id')

def set_current_doc_id(doc_id: str):
    """Set current document ID in session"""
    session['doc_id'] = doc_id


class DOCXParser:
    """Parse DOCX files preserving all content"""
    
    def __init__(self, docx_path: str):
        self.docx_path = Path(docx_path)
        self.images: Dict[str, str] = {}
        self.content: List[Dict] = []
        
    def parse(self) -> Dict[str, Any]:
        """Parse DOCX and return structured content"""
        doc = Document(self.docx_path)
        
        # Extract metadata
        title = doc.core_properties.title or self.docx_path.stem
        author = doc.core_properties.author or ""
        
        # Extract images
        self._extract_images(doc)
        
        # Parse content
        for element in doc.element.body:
            if element.tag.endswith('p'):
                self._parse_paragraph(element, doc)
            elif element.tag.endswith('tbl'):
                self._parse_table(element, doc)
        
        return {
            "title": title,
            "author": author,
            "content": self.content,
            "images": self.images,
        }
    
    def _extract_images(self, doc: Document):
        """Extract all images from DOCX as base64"""
        try:
            for rel_id, rel in doc.part.rels.items():
                if "image" in rel.reltype:
                    try:
                        image_data = rel.target_part.blob
                        content_type = rel.target_part.content_type
                        
                        if 'png' in content_type:
                            fmt = 'png'
                        elif 'jpeg' in content_type or 'jpg' in content_type:
                            fmt = 'jpeg'
                        elif 'gif' in content_type:
                            fmt = 'gif'
                        else:
                            fmt = 'png'
                        
                        b64 = base64.b64encode(image_data).decode('utf-8')
                        self.images[rel_id] = f"data:image/{fmt};base64,{b64}"
                    except:
                        pass
        except:
            pass
    
    def _parse_paragraph(self, element, doc):
        """Parse paragraph preserving formatting"""
        from docx.text.paragraph import Paragraph
        
        para = Paragraph(element, doc)
        
        # Get style info
        style_name = para.style.name if para.style else "Normal"
        
        # Check if heading
        heading_level = 0
        if 'Heading' in style_name:
            match = re.search(r'Heading\s*(\d+)', style_name)
            if match:
                heading_level = int(match.group(1))
        elif style_name.lower() == 'title':
            heading_level = 1
        
        # Build HTML for paragraph with inline formatting
        html_parts = []
        for run in para.runs:
            text = run.text
            if not text:
                continue
            
            # Apply inline formatting
            if run.bold:
                text = f"<strong>{text}</strong>"
            if run.italic:
                text = f"<em>{text}</em>"
            if run.underline:
                text = f"<u>{text}</u>"
            
            html_parts.append(text)
        
        html_content = "".join(html_parts)
        
        # Check for images in paragraph
        images = []
        for blip in element.findall('.//' + qn('a:blip')):
            embed = blip.get(qn('r:embed'))
            if embed and embed in self.images:
                images.append(self.images[embed])
        
        if html_content or images:
            self.content.append({
                "type": "heading" if heading_level else "paragraph",
                "level": heading_level,
                "html": html_content,
                "images": images,
                "alignment": self._get_alignment(para),
            })
    
    def _parse_table(self, element, doc):
        """Parse table preserving structure"""
        from docx.table import Table
        
        table = Table(element, doc)
        
        rows = []
        for row in table.rows:
            cells = []
            for cell in row.cells:
                # Get cell HTML content
                cell_html = ""
                for para in cell.paragraphs:
                    parts = []
                    for run in para.runs:
                        text = run.text
                        if run.bold:
                            text = f"<strong>{text}</strong>"
                        if run.italic:
                            text = f"<em>{text}</em>"
                        parts.append(text)
                    cell_html += "".join(parts)
                cells.append(cell_html)
            rows.append(cells)
        
        if rows:
            self.content.append({
                "type": "table",
                "rows": rows,
            })
    
    def _get_alignment(self, para) -> str:
        if para.alignment == WD_ALIGN_PARAGRAPH.CENTER:
            return "center"
        elif para.alignment == WD_ALIGN_PARAGRAPH.RIGHT:
            return "right"
        elif para.alignment == WD_ALIGN_PARAGRAPH.JUSTIFY:
            return "justify"
        return "left"


# ============================================================
# HTML TEMPLATES
# ============================================================

EDITOR_HTML = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Visual Book Editor</title>
    
    <!-- CKEditor 5 -->
    <script src="https://cdn.ckeditor.com/ckeditor5/41.0.0/super-build/ckeditor.js"></script>
    
    <style>
        :root {
            --primary: #2563eb;
            --primary-dark: #1d4ed8;
            --bg-dark: #1e293b;
            --bg-light: #f8fafc;
            --text: #334155;
            --border: #e2e8f0;
        }
        
        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }
        
        body {
            font-family: 'Segoe UI', system-ui, sans-serif;
            background: var(--bg-light);
            color: var(--text);
        }
        
        /* Header */
        .header {
            background: var(--bg-dark);
            color: white;
            padding: 0.75rem 1.5rem;
            display: flex;
            align-items: center;
            justify-content: space-between;
            position: fixed;
            top: 0;
            left: 0;
            right: 0;
            z-index: 1000;
            box-shadow: 0 2px 10px rgba(0,0,0,0.2);
        }
        
        .header h1 {
            font-size: 1.25rem;
            font-weight: 600;
            display: flex;
            align-items: center;
            gap: 0.5rem;
        }
        
        .header-actions {
            display: flex;
            gap: 0.75rem;
        }
        
        .btn {
            padding: 0.5rem 1rem;
            border: none;
            border-radius: 6px;
            cursor: pointer;
            font-size: 0.875rem;
            font-weight: 500;
            transition: all 0.2s;
            display: flex;
            align-items: center;
            gap: 0.5rem;
        }
        
        .btn-primary {
            background: var(--primary);
            color: white;
        }
        
        .btn-primary:hover {
            background: var(--primary-dark);
        }
        
        .btn-secondary {
            background: #475569;
            color: white;
        }
        
        .btn-secondary:hover {
            background: #334155;
        }
        
        .btn-success {
            background: #059669;
            color: white;
        }
        
        .btn-success:hover {
            background: #047857;
        }
        
        /* Layout */
        .container {
            display: flex;
            margin-top: 56px;
            min-height: calc(100vh - 56px);
        }
        
        /* Sidebar */
        .sidebar {
            width: 280px;
            background: white;
            border-right: 1px solid var(--border);
            padding: 1rem;
            overflow-y: auto;
            position: fixed;
            left: 0;
            top: 56px;
            bottom: 0;
        }
        
        .sidebar h3 {
            font-size: 0.75rem;
            text-transform: uppercase;
            letter-spacing: 0.5px;
            color: #64748b;
            margin-bottom: 0.75rem;
            padding-bottom: 0.5rem;
            border-bottom: 1px solid var(--border);
        }
        
        .page-list {
            list-style: none;
        }
        
        .page-item {
            padding: 0.75rem;
            margin-bottom: 0.5rem;
            background: var(--bg-light);
            border-radius: 6px;
            cursor: pointer;
            font-size: 0.875rem;
            transition: all 0.2s;
            display: flex;
            align-items: center;
            gap: 0.5rem;
        }
        
        .page-item:hover {
            background: #e2e8f0;
        }
        
        .page-item.active {
            background: var(--primary);
            color: white;
        }
        
        .page-number {
            background: rgba(0,0,0,0.1);
            padding: 0.25rem 0.5rem;
            border-radius: 4px;
            font-size: 0.75rem;
            font-weight: 600;
        }
        
        /* Main Editor Area */
        .main-editor {
            flex: 1;
            margin-left: 280px;
            padding: 2rem;
            display: flex;
            flex-direction: column;
            align-items: center;
        }
        
        /* Page Canvas */
        .page-canvas {
            width: 210mm;
            min-height: 297mm;
            background: white;
            box-shadow: 0 4px 20px rgba(0,0,0,0.15);
            padding: 25mm 20mm;
            margin-bottom: 2rem;
        }
        
        /* Editor Styles */
        .ck-editor__editable {
            min-height: 250mm !important;
            font-family: 'Times New Roman', Georgia, serif !important;
            font-size: 12pt !important;
            line-height: 1.6 !important;
        }
        
        .ck-editor__editable h1 {
            font-size: 24pt !important;
            color: #1a365d;
            margin-bottom: 0.5em;
        }
        
        .ck-editor__editable h2 {
            font-size: 18pt !important;
            color: #2c5282;
            margin-top: 1em;
            margin-bottom: 0.5em;
        }
        
        .ck-editor__editable h3 {
            font-size: 14pt !important;
            color: #2d3748;
            margin-top: 0.8em;
            margin-bottom: 0.4em;
        }
        
        .ck-editor__editable p {
            margin-bottom: 0.6em;
            text-align: justify;
        }
        
        .ck-editor__editable table {
            width: 100%;
            border-collapse: collapse;
            margin: 1em 0;
        }
        
        .ck-editor__editable table th,
        .ck-editor__editable table td {
            border: 1px solid #cbd5e0;
            padding: 8px 12px;
        }
        
        .ck-editor__editable table th {
            background: #1a365d;
            color: white;
        }
        
        .ck-editor__editable img {
            max-width: 100%;
            height: auto;
        }
        
        /* Design Panel */
        .design-panel {
            width: 300px;
            background: white;
            border-left: 1px solid var(--border);
            padding: 1rem;
            position: fixed;
            right: 0;
            top: 56px;
            bottom: 0;
            overflow-y: auto;
        }
        
        .design-panel h3 {
            font-size: 0.75rem;
            text-transform: uppercase;
            letter-spacing: 0.5px;
            color: #64748b;
            margin-bottom: 0.75rem;
            margin-top: 1rem;
        }
        
        .design-panel h3:first-child {
            margin-top: 0;
        }
        
        .design-group {
            margin-bottom: 1rem;
        }
        
        .design-group label {
            display: block;
            font-size: 0.8rem;
            color: #64748b;
            margin-bottom: 0.25rem;
        }
        
        .design-group select,
        .design-group input {
            width: 100%;
            padding: 0.5rem;
            border: 1px solid var(--border);
            border-radius: 4px;
            font-size: 0.875rem;
        }
        
        .color-picker {
            display: flex;
            gap: 0.5rem;
            align-items: center;
        }
        
        .color-picker input[type="color"] {
            width: 40px;
            height: 40px;
            padding: 0;
            border: none;
            cursor: pointer;
        }
        
        /* Theme Presets */
        .theme-presets {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 0.5rem;
        }
        
        .theme-preset {
            aspect-ratio: 1;
            border-radius: 6px;
            cursor: pointer;
            border: 2px solid transparent;
            transition: all 0.2s;
        }
        
        .theme-preset:hover {
            transform: scale(1.05);
        }
        
        .theme-preset.active {
            border-color: var(--primary);
        }
        
        /* Upload Zone */
        .upload-zone {
            border: 2px dashed var(--border);
            border-radius: 12px;
            padding: 4rem 2rem;
            text-align: center;
            background: white;
            max-width: 600px;
            margin: 4rem auto;
        }
        
        .upload-zone:hover {
            border-color: var(--primary);
            background: #f0f9ff;
        }
        
        .upload-icon {
            font-size: 4rem;
            margin-bottom: 1rem;
        }
        
        .upload-title {
            font-size: 1.5rem;
            font-weight: 600;
            margin-bottom: 0.5rem;
        }
        
        .upload-hint {
            color: #64748b;
            margin-bottom: 1.5rem;
        }
        
        /* Modal */
        .modal {
            display: none;
            position: fixed;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            background: rgba(0,0,0,0.5);
            z-index: 2000;
            align-items: center;
            justify-content: center;
        }
        
        .modal.active {
            display: flex;
        }
        
        .modal-content {
            background: white;
            border-radius: 12px;
            padding: 2rem;
            max-width: 500px;
            width: 90%;
        }
        
        .modal-title {
            font-size: 1.25rem;
            font-weight: 600;
            margin-bottom: 1rem;
        }
        
        /* Progress */
        .progress-bar {
            height: 8px;
            background: #e2e8f0;
            border-radius: 4px;
            overflow: hidden;
            margin: 1rem 0;
        }
        
        .progress-fill {
            height: 100%;
            background: var(--primary);
            width: 0%;
            transition: width 0.3s;
        }
        
        /* Responsive */
        @media (max-width: 1200px) {
            .design-panel {
                display: none;
            }
            
            .main-editor {
                margin-right: 0;
            }
        }
        
        @media (max-width: 900px) {
            .sidebar {
                display: none;
            }
            
            .main-editor {
                margin-left: 0;
            }
            
            .page-canvas {
                width: 100%;
                min-height: auto;
            }
        }
    </style>
</head>
<body>
    <!-- Header -->
    <header class="header">
        <h1>📚 Visual Book Editor</h1>
        <div class="header-actions">
            <button class="btn btn-secondary" onclick="saveDocument()">
                💾 Save
            </button>
            <button class="btn btn-primary" onclick="showExportModal()">
                📄 Export PDF
            </button>
        </div>
    </header>
    
    <div class="container">
        <!-- Sidebar - Page Navigator -->
        <aside class="sidebar" id="sidebar">
            <h3>📑 Pages</h3>
            <ul class="page-list" id="pageList">
                <!-- Pages will be populated dynamically -->
            </ul>
            <button class="btn btn-secondary" style="width: 100%; margin-top: 1rem;" onclick="addNewPage()">
                + Add Page
            </button>
        </aside>
        
        <!-- Main Editor -->
        <main class="main-editor" id="mainEditor">
            {% if not has_document %}
            <!-- Upload Zone -->
            <div class="upload-zone" id="uploadZone" onclick="document.getElementById('fileInput').click()">
                <div class="upload-icon">📄</div>
                <div class="upload-title">Upload Your DOCX File</div>
                <div class="upload-hint">Drag & drop or click to browse</div>
                <button class="btn btn-primary">Choose File</button>
            </div>
            <input type="file" id="fileInput" accept=".docx" style="display: none;" onchange="uploadFile(this)">
            {% else %}
            <!-- Editor Canvas -->
            <div class="page-canvas" id="pageCanvas">
                <div id="editor">
                    {{ content | safe }}
                </div>
            </div>
            {% endif %}
        </main>
        
        <!-- Design Panel -->
        <aside class="design-panel" id="designPanel">
            <h3>🎨 Page Design</h3>
            
            <div class="design-group">
                <label>Page Size</label>
                <select id="pageSize" onchange="updatePageSize()">
                    <option value="a4">A4 (210 × 297 mm)</option>
                    <option value="letter">Letter (8.5 × 11 in)</option>
                    <option value="a5">A5 (148 × 210 mm)</option>
                </select>
            </div>
            
            <div class="design-group">
                <label>Margins</label>
                <select id="margins" onchange="updateMargins()">
                    <option value="normal">Normal (2.5 cm)</option>
                    <option value="narrow">Narrow (1.5 cm)</option>
                    <option value="wide">Wide (3.5 cm)</option>
                </select>
            </div>
            
            <h3>📝 Typography</h3>
            
            <div class="design-group">
                <label>Body Font</label>
                <select id="bodyFont" onchange="updateFont()">
                    <option value="'Times New Roman', serif">Times New Roman</option>
                    <option value="Georgia, serif">Georgia</option>
                    <option value="'Palatino Linotype', serif">Palatino</option>
                    <option value="Arial, sans-serif">Arial</option>
                    <option value="'Segoe UI', sans-serif">Segoe UI</option>
                </select>
            </div>
            
            <div class="design-group">
                <label>Font Size</label>
                <select id="fontSize" onchange="updateFontSize()">
                    <option value="10pt">10pt</option>
                    <option value="11pt">11pt</option>
                    <option value="12pt" selected>12pt</option>
                    <option value="14pt">14pt</option>
                </select>
            </div>
            
            <div class="design-group">
                <label>Line Spacing</label>
                <select id="lineSpacing" onchange="updateLineSpacing()">
                    <option value="1.0">Single (1.0)</option>
                    <option value="1.15">1.15</option>
                    <option value="1.5">1.5</option>
                    <option value="2.0" selected>Double (2.0)</option>
                </select>
            </div>
            
            <h3>🎨 Colors</h3>
            
            <div class="design-group">
                <label>Heading Color</label>
                <div class="color-picker">
                    <input type="color" id="headingColor" value="#1a365d" onchange="updateHeadingColor()">
                    <span id="headingColorValue">#1a365d</span>
                </div>
            </div>
            
            <div class="design-group">
                <label>Accent Color</label>
                <div class="color-picker">
                    <input type="color" id="accentColor" value="#2563eb" onchange="updateAccentColor()">
                    <span id="accentColorValue">#2563eb</span>
                </div>
            </div>
            
            <h3>🎯 Quick Themes</h3>
            <div class="theme-presets">
                <div class="theme-preset active" style="background: linear-gradient(135deg, #1a365d, #c53030);" 
                     onclick="applyTheme('academic')" title="Academic"></div>
                <div class="theme-preset" style="background: linear-gradient(135deg, #1a202c, #3182ce);" 
                     onclick="applyTheme('modern')" title="Modern"></div>
                <div class="theme-preset" style="background: linear-gradient(135deg, #44337a, #d69e2e);" 
                     onclick="applyTheme('elegant')" title="Elegant"></div>
                <div class="theme-preset" style="background: linear-gradient(135deg, #0d2137, #38a169);" 
                     onclick="applyTheme('business')" title="Business"></div>
                <div class="theme-preset" style="background: linear-gradient(135deg, #1a472a, #dd6b20);" 
                     onclick="applyTheme('textbook')" title="Textbook"></div>
                <div class="theme-preset" style="background: linear-gradient(135deg, #2d3748, #718096);" 
                     onclick="applyTheme('novel')" title="Novel"></div>
            </div>
        </aside>
    </div>
    
    <!-- Export Modal -->
    <div class="modal" id="exportModal">
        <div class="modal-content">
            <div class="modal-title">📄 Export to PDF</div>
            <div class="design-group">
                <label>PDF Quality</label>
                <select id="pdfQuality">
                    <option value="standard">Standard (faster)</option>
                    <option value="high" selected>High Quality</option>
                    <option value="print">Print Quality</option>
                </select>
            </div>
            <div class="design-group">
                <label>Include</label>
                <div>
                    <label><input type="checkbox" id="includeToc" checked> Table of Contents</label><br>
                    <label><input type="checkbox" id="includePageNumbers" checked> Page Numbers</label><br>
                    <label><input type="checkbox" id="includeHeaders" checked> Headers/Footers</label>
                </div>
            </div>
            <div class="progress-bar" id="exportProgress" style="display: none;">
                <div class="progress-fill" id="exportProgressFill"></div>
            </div>
            <div style="display: flex; gap: 1rem; margin-top: 1.5rem;">
                <button class="btn btn-secondary" onclick="hideExportModal()">Cancel</button>
                <button class="btn btn-success" onclick="exportPDF()">Export PDF</button>
            </div>
        </div>
    </div>
    
    <script>
        let editor = null;
        let documentData = null;
        let currentTheme = 'academic';
        
        // Initialize CKEditor if content exists
        {% if has_document %}
        document.addEventListener('DOMContentLoaded', function() {
            initEditor();
        });
        {% endif %}
        
        async function initEditor() {
            try {
                editor = await CKEDITOR.ClassicEditor.create(document.querySelector('#editor'), {
                    toolbar: {
                        items: [
                            'heading', '|',
                            'bold', 'italic', 'underline', 'strikethrough', '|',
                            'fontSize', 'fontFamily', 'fontColor', 'fontBackgroundColor', '|',
                            'alignment', '|',
                            'bulletedList', 'numberedList', 'outdent', 'indent', '|',
                            'link', 'insertImage', 'insertTable', '|',
                            'blockQuote', 'horizontalLine', '|',
                            'undo', 'redo', '|',
                            'findAndReplace', 'selectAll'
                        ],
                        shouldNotGroupWhenFull: true
                    },
                    heading: {
                        options: [
                            { model: 'paragraph', title: 'Paragraph', class: 'ck-heading_paragraph' },
                            { model: 'heading1', view: 'h1', title: 'Heading 1', class: 'ck-heading_heading1' },
                            { model: 'heading2', view: 'h2', title: 'Heading 2', class: 'ck-heading_heading2' },
                            { model: 'heading3', view: 'h3', title: 'Heading 3', class: 'ck-heading_heading3' },
                            { model: 'heading4', view: 'h4', title: 'Heading 4', class: 'ck-heading_heading4' }
                        ]
                    },
                    fontSize: {
                        options: ['10', '11', '12', '14', '16', '18', '20', '24', '28', '36']
                    },
                    fontFamily: {
                        options: [
                            'default',
                            'Times New Roman, serif',
                            'Georgia, serif',
                            'Palatino Linotype, serif',
                            'Arial, sans-serif',
                            'Segoe UI, sans-serif',
                            'Helvetica, sans-serif',
                            'Courier New, monospace'
                        ]
                    },
                    table: {
                        contentToolbar: ['tableColumn', 'tableRow', 'mergeTableCells', 'tableProperties', 'tableCellProperties']
                    },
                    image: {
                        toolbar: ['imageStyle:inline', 'imageStyle:block', 'imageStyle:side', '|', 'imageTextAlternative']
                    }
                });
                
                console.log('CKEditor initialized');
            } catch (error) {
                console.error('CKEditor initialization error:', error);
            }
        }
        
        // File Upload
        async function uploadFile(input) {
            const file = input.files[0];
            if (!file) return;
            
            const formData = new FormData();
            formData.append('file', file);
            
            try {
                const response = await fetch('/upload', {
                    method: 'POST',
                    body: formData
                });
                
                const result = await response.json();
                
                if (result.success) {
                    window.location.reload();
                } else {
                    alert('Upload failed: ' + result.error);
                }
            } catch (error) {
                alert('Upload error: ' + error.message);
            }
        }
        
        // Drag and drop
        const uploadZone = document.getElementById('uploadZone');
        if (uploadZone) {
            uploadZone.addEventListener('dragover', (e) => {
                e.preventDefault();
                uploadZone.style.borderColor = '#2563eb';
                uploadZone.style.background = '#f0f9ff';
            });
            
            uploadZone.addEventListener('dragleave', () => {
                uploadZone.style.borderColor = '#e2e8f0';
                uploadZone.style.background = 'white';
            });
            
            uploadZone.addEventListener('drop', (e) => {
                e.preventDefault();
                const files = e.dataTransfer.files;
                if (files.length > 0) {
                    document.getElementById('fileInput').files = files;
                    uploadFile(document.getElementById('fileInput'));
                }
            });
        }
        
        // Design Controls
        function updateFont() {
            const font = document.getElementById('bodyFont').value;
            document.querySelector('.ck-editor__editable').style.fontFamily = font;
        }
        
        function updateFontSize() {
            const size = document.getElementById('fontSize').value;
            document.querySelector('.ck-editor__editable').style.fontSize = size;
        }
        
        function updateLineSpacing() {
            const spacing = document.getElementById('lineSpacing').value;
            document.querySelector('.ck-editor__editable').style.lineHeight = spacing;
        }
        
        function updateHeadingColor() {
            const color = document.getElementById('headingColor').value;
            document.getElementById('headingColorValue').textContent = color;
            
            const style = document.createElement('style');
            style.textContent = `
                .ck-editor__editable h1, .ck-editor__editable h2, .ck-editor__editable h3 {
                    color: ${color} !important;
                }
            `;
            document.head.appendChild(style);
        }
        
        function updateAccentColor() {
            const color = document.getElementById('accentColor').value;
            document.getElementById('accentColorValue').textContent = color;
        }
        
        function updatePageSize() {
            const size = document.getElementById('pageSize').value;
            const canvas = document.querySelector('.page-canvas');
            
            switch(size) {
                case 'a4':
                    canvas.style.width = '210mm';
                    canvas.style.minHeight = '297mm';
                    break;
                case 'letter':
                    canvas.style.width = '8.5in';
                    canvas.style.minHeight = '11in';
                    break;
                case 'a5':
                    canvas.style.width = '148mm';
                    canvas.style.minHeight = '210mm';
                    break;
            }
        }
        
        function updateMargins() {
            const margins = document.getElementById('margins').value;
            const canvas = document.querySelector('.page-canvas');
            
            switch(margins) {
                case 'normal':
                    canvas.style.padding = '25mm 20mm';
                    break;
                case 'narrow':
                    canvas.style.padding = '15mm 15mm';
                    break;
                case 'wide':
                    canvas.style.padding = '35mm 30mm';
                    break;
            }
        }
        
        // Themes
        const themes = {
            academic: { heading: '#1a365d', accent: '#c53030', font: "'Times New Roman', serif" },
            modern: { heading: '#1a202c', accent: '#3182ce', font: "'Segoe UI', sans-serif" },
            elegant: { heading: '#44337a', accent: '#d69e2e', font: "'Palatino Linotype', serif" },
            business: { heading: '#0d2137', accent: '#38a169', font: "Arial, sans-serif" },
            textbook: { heading: '#1a472a', accent: '#dd6b20', font: "Georgia, serif" },
            novel: { heading: '#2d3748', accent: '#718096', font: "'Palatino Linotype', serif" }
        };
        
        function applyTheme(themeName) {
            const theme = themes[themeName];
            if (!theme) return;
            
            currentTheme = themeName;
            
            // Update UI
            document.querySelectorAll('.theme-preset').forEach(el => el.classList.remove('active'));
            event.target.classList.add('active');
            
            // Update colors
            document.getElementById('headingColor').value = theme.heading;
            document.getElementById('headingColorValue').textContent = theme.heading;
            updateHeadingColor();
            
            document.getElementById('accentColor').value = theme.accent;
            document.getElementById('accentColorValue').textContent = theme.accent;
            
            // Update font
            document.getElementById('bodyFont').value = theme.font;
            updateFont();
        }
        
        // Save
        async function saveDocument() {
            if (!editor) return;
            
            const content = editor.getData();
            
            try {
                const response = await fetch('/save', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ content: content, theme: currentTheme })
                });
                
                const result = await response.json();
                
                if (result.success) {
                    alert('Document saved!');
                } else {
                    alert('Save failed: ' + result.error);
                }
            } catch (error) {
                alert('Save error: ' + error.message);
            }
        }
        
        // Export
        function showExportModal() {
            document.getElementById('exportModal').classList.add('active');
        }
        
        function hideExportModal() {
            document.getElementById('exportModal').classList.remove('active');
        }
        
        async function exportPDF() {
            if (!editor) return;
            
            const content = editor.getData();
            const progressBar = document.getElementById('exportProgress');
            const progressFill = document.getElementById('exportProgressFill');
            
            progressBar.style.display = 'block';
            progressFill.style.width = '30%';
            
            try {
                const response = await fetch('/export-pdf', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({
                        content: content,
                        theme: currentTheme,
                        pageSize: document.getElementById('pageSize').value,
                        margins: document.getElementById('margins').value,
                        fontSize: document.getElementById('fontSize').value,
                        lineSpacing: document.getElementById('lineSpacing').value,
                        headingColor: document.getElementById('headingColor').value,
                        includeToc: document.getElementById('includeToc').checked,
                        includePageNumbers: document.getElementById('includePageNumbers').checked,
                        includeHeaders: document.getElementById('includeHeaders').checked
                    })
                });
                
                progressFill.style.width = '80%';
                
                if (response.ok) {
                    const blob = await response.blob();
                    const url = window.URL.createObjectURL(blob);
                    const a = document.createElement('a');
                    a.href = url;
                    a.download = 'book_designed.pdf';
                    a.click();
                    window.URL.revokeObjectURL(url);
                    
                    progressFill.style.width = '100%';
                    setTimeout(() => {
                        hideExportModal();
                        progressBar.style.display = 'none';
                        progressFill.style.width = '0%';
                    }, 500);
                } else {
                    const error = await response.json();
                    alert('Export failed: ' + error.error);
                    progressBar.style.display = 'none';
                }
            } catch (error) {
                alert('Export error: ' + error.message);
                progressBar.style.display = 'none';
            }
        }
        
        // Add page
        function addNewPage() {
            if (editor) {
                editor.execute('input', { text: '\\n\\n--- Page Break ---\\n\\n' });
            }
        }
    </script>
</body>
</html>
'''


@app.route('/')
def index():
    doc_id = get_current_doc_id()
    doc_data = load_document_data(doc_id) if doc_id else None
    has_document = doc_data is not None
    content = doc_data.get('content', '') if doc_data else ''
    return render_template_string(EDITOR_HTML, has_document=has_document, content=content)


@app.route('/upload', methods=['POST'])
def upload():
    if 'file' not in request.files:
        return jsonify({"success": False, "error": "No file uploaded"})
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({"success": False, "error": "No file selected"})
    
    if not file.filename.endswith('.docx'):
        return jsonify({"success": False, "error": "Please upload a .docx file"})
    
    try:
        # Save file
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # Parse DOCX
        parser = DOCXParser(filepath)
        doc_data = parser.parse()
        
        # Convert to HTML for editor
        html_content = convert_to_editor_html(doc_data)
        
        # Generate document ID and save to file
        import hashlib
        doc_id = hashlib.md5(f"{filename}{datetime.now().isoformat()}".encode()).hexdigest()[:12]
        
        save_document_data(doc_id, {
            'content': html_content,
            'title': doc_data['title'],
            'author': doc_data['author'],
            'filename': filename,
        })
        
        # Store only doc_id in session (small)
        set_current_doc_id(doc_id)
        
        # Cleanup uploaded file
        os.remove(filepath)
        
        return jsonify({"success": True})
        
    except Exception as e:
        import traceback
        traceback.print_exc()
        return jsonify({"success": False, "error": str(e)})


def convert_to_editor_html(doc_data: Dict) -> str:
    """Convert parsed document to editor HTML"""
    html_parts = []
    
    # Add title
    if doc_data.get('title'):
        html_parts.append(f"<h1>{doc_data['title']}</h1>")
    
    # Add content
    for item in doc_data.get('content', []):
        if item['type'] == 'heading':
            level = item.get('level', 2)
            html_parts.append(f"<h{level}>{item['html']}</h{level}>")
        
        elif item['type'] == 'paragraph':
            align = item.get('alignment', 'left')
            style = f' style="text-align: {align};"' if align != 'left' else ''
            html_parts.append(f"<p{style}>{item['html']}</p>")
            
            # Add images after paragraph
            for img_src in item.get('images', []):
                html_parts.append(f'<figure><img src="{img_src}" alt="Image"></figure>')
        
        elif item['type'] == 'table':
            table_html = ['<table><tbody>']
            for i, row in enumerate(item.get('rows', [])):
                tag = 'th' if i == 0 else 'td'
                cells = ''.join(f'<{tag}>{cell}</{tag}>' for cell in row)
                table_html.append(f'<tr>{cells}</tr>')
            table_html.append('</tbody></table>')
            html_parts.append(''.join(table_html))
    
    return '\n'.join(html_parts)


@app.route('/save', methods=['POST'])
def save():
    try:
        data = request.get_json()
        doc_id = get_current_doc_id()
        
        if doc_id:
            doc_data = load_document_data(doc_id) or {}
            doc_data['content'] = data.get('content', '')
            doc_data['theme'] = data.get('theme', 'academic')
            save_document_data(doc_id, doc_data)
        
        return jsonify({"success": True})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)})


@app.route('/export-pdf', methods=['POST'])
def export_pdf():
    try:
        data = request.get_json()
        content = data.get('content', '')
        
        # Get settings
        page_size = data.get('pageSize', 'a4')
        margins = data.get('margins', 'normal')
        font_size = data.get('fontSize', '12pt')
        line_spacing = data.get('lineSpacing', '1.6')
        heading_color = data.get('headingColor', '#1a365d')
        include_page_numbers = data.get('includePageNumbers', True)
        
        # Build PDF HTML
        margin_values = {'normal': '2.5cm', 'narrow': '1.5cm', 'wide': '3.5cm'}
        margin = margin_values.get(margins, '2.5cm')
        
        html_template = f'''
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <style>
        @page {{
            size: {page_size.upper()};
            margin: {margin};
            {'@bottom-center { content: counter(page); font-size: 10pt; }' if include_page_numbers else ''}
        }}
        
        body {{
            font-family: 'Times New Roman', Georgia, serif;
            font-size: {font_size};
            line-height: {line_spacing};
            color: #333;
        }}
        
        h1, h2, h3, h4 {{
            color: {heading_color};
            page-break-after: avoid;
        }}
        
        h1 {{ font-size: 24pt; margin-bottom: 0.5em; }}
        h2 {{ font-size: 18pt; margin-top: 1.5em; margin-bottom: 0.5em; }}
        h3 {{ font-size: 14pt; margin-top: 1.2em; margin-bottom: 0.4em; }}
        
        p {{
            margin-bottom: 0.8em;
            text-align: justify;
            orphans: 3;
            widows: 3;
        }}
        
        table {{
            width: 100%;
            border-collapse: collapse;
            margin: 1em 0;
            page-break-inside: avoid;
        }}
        
        th, td {{
            border: 1px solid #ccc;
            padding: 8px 12px;
        }}
        
        th {{
            background: {heading_color};
            color: white;
        }}
        
        img {{
            max-width: 100%;
            height: auto;
        }}
        
        figure {{
            margin: 1.5em 0;
            text-align: center;
            page-break-inside: avoid;
        }}
    </style>
</head>
<body>
{content}
</body>
</html>
'''
        
        # Generate PDF
        html = HTML(string=html_template)
        pdf_bytes = html.write_pdf()
        
        # Return PDF
        return send_file(
            BytesIO(pdf_bytes),
            mimetype='application/pdf',
            as_attachment=True,
            download_name='book_designed.pdf'
        )
        
    except Exception as e:
        import traceback
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500


if __name__ == '__main__':
    print("""
╔══════════════════════════════════════════════════════════════════════╗
║              VISUAL BOOK EDITOR                                      ║
╠══════════════════════════════════════════════════════════════════════╣
║  Open your browser to: http://localhost:5000                        ║
║                                                                      ║
║  Features:                                                           ║
║  • Upload DOCX files                                                 ║
║  • Visual WYSIWYG editing                                           ║
║  • Format text, tables, images                                      ║
║  • Design with themes and colors                                    ║
║  • Export to PDF                                                    ║
╚══════════════════════════════════════════════════════════════════════╝
""")
    app.run(host='0.0.0.0', port=5001, debug=True)
