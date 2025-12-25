"""
Intelligent Book Formatter - Professional PDF Generation with WeasyPrint
=========================================================================

This module creates publication-quality PDF books with:
- Typographic intelligence (widow/orphan control, heading protection)
- Professional chapter openers with algorithmic SVG art
- Smart image and table placement
- Running headers/footers with page numbers
- Drop caps, pull quotes, sidebars
- Right-hand chapter starts

Author: AI Book Generator System
"""

import os
import re
import math
import random
import hashlib
from typing import List, Dict, Optional, Tuple
from dataclasses import dataclass, field
from pathlib import Path
from datetime import datetime

# Try to import optional dependencies
try:
    from jinja2 import Environment, BaseLoader
    JINJA2_AVAILABLE = True
except ImportError:
    JINJA2_AVAILABLE = False
    print("⚠️  Jinja2 not installed. Run: pip install jinja2")

try:
    from weasyprint import HTML, CSS
    WEASYPRINT_AVAILABLE = True
except ImportError:
    WEASYPRINT_AVAILABLE = False
    print("⚠️  WeasyPrint not installed. Run: pip install weasyprint")


# =============================================================================
# HELPER FUNCTIONS
# =============================================================================

def flexible_import(module_name: str):
    """
    Try to import a module using multiple path strategies.
    
    Tries in order:
    1. books.src.{module_name}
    2. src.{module_name}
    3. Direct module_name
    
    This helps handle different execution contexts.
    """
    import importlib
    
    for path in [f"books.src.{module_name}", f"src.{module_name}", module_name]:
        try:
            return importlib.import_module(path)
        except ImportError:
            continue
    
    # If all fail, raise the error from the last attempt
    raise ImportError(f"Cannot import {module_name} from any path")


# =============================================================================
# DATA STRUCTURES
# =============================================================================

@dataclass
class BookMetadata:
    """Book metadata for title pages and headers."""
    title: str = "Untitled Book"
    subtitle: str = ""
    author: str = "Unknown Author"
    publisher: str = "Parj Africa Publishers Ltd"
    year: int = field(default_factory=lambda: datetime.now().year)
    isbn: str = ""
    dedication: str = ""
    preface: str = ""
    

@dataclass
class ChapterContent:
    """Represents a single chapter with its content."""
    number: int
    title: str
    content: str  # Markdown or HTML content
    epigraph: str = ""  # Opening quote
    epigraph_author: str = ""


@dataclass 
class ImageInfo:
    """Information about an image for intelligent placement."""
    path: str
    caption: str = ""
    width: int = 0
    height: int = 0
    placement: str = "auto"  # auto, full, float-right, float-left
    
    @property
    def is_wide(self) -> bool:
        """Determine if image should span full width."""
        if self.width and self.height:
            return self.width / self.height > 1.5 or self.width > 600
        return False


# =============================================================================
# SVG ART GENERATOR - Algorithmic Chapter Header Art
# =============================================================================

class AlgorithmicArtGenerator:
    """
    Generates unique geometric SVG patterns for chapter headers.
    Each chapter gets a deterministic but unique pattern based on chapter number.
    """
    
    # Color palettes for different styles
    PALETTES = {
        'academic': ['#1a365d', '#2c5282', '#3182ce', '#63b3ed', '#bee3f8'],
        'warm': ['#7c2d12', '#c2410c', '#ea580c', '#fb923c', '#fed7aa'],
        'earth': ['#365314', '#4d7c0f', '#65a30d', '#84cc16', '#d9f99d'],
        'royal': ['#4c1d95', '#6d28d9', '#8b5cf6', '#a78bfa', '#ddd6fe'],
        'monochrome': ['#18181b', '#3f3f46', '#71717a', '#a1a1aa', '#d4d4d8'],
    }
    
    def __init__(self, style: str = 'academic'):
        self.style = style
        self.palette = self.PALETTES.get(style, self.PALETTES['academic'])
    
    def _seeded_random(self, seed: int, index: int) -> float:
        """Deterministic random based on seed and index."""
        combined = hashlib.md5(f"{seed}-{index}".encode()).hexdigest()
        return int(combined[:8], 16) / 0xFFFFFFFF
    
    def generate_geometric_pattern(self, chapter_num: int, width: int = 700, height: int = 120) -> str:
        """
        Generate a unique geometric SVG pattern for a chapter.
        
        The pattern is deterministic based on chapter number.
        """
        seed = chapter_num * 12345
        
        # Choose pattern type based on chapter number
        pattern_type = chapter_num % 5
        
        if pattern_type == 0:
            return self._create_circles_pattern(seed, width, height)
        elif pattern_type == 1:
            return self._create_lines_pattern(seed, width, height)
        elif pattern_type == 2:
            return self._create_hexagon_pattern(seed, width, height)
        elif pattern_type == 3:
            return self._create_wave_pattern(seed, width, height)
        else:
            return self._create_dots_pattern(seed, width, height)
    
    def _create_circles_pattern(self, seed: int, width: int, height: int) -> str:
        """Create overlapping circles pattern."""
        elements = []
        num_circles = 8
        
        for i in range(num_circles):
            cx = width * (i + 0.5) / num_circles
            cy = height / 2 + (self._seeded_random(seed, i) - 0.5) * 40
            r = 20 + self._seeded_random(seed, i + 100) * 30
            color = self.palette[i % len(self.palette)]
            opacity = 0.3 + self._seeded_random(seed, i + 200) * 0.4
            
            elements.append(
                f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" '
                f'fill="{color}" opacity="{opacity:.2f}"/>'
            )
        
        return self._wrap_svg(elements, width, height)
    
    def _create_lines_pattern(self, seed: int, width: int, height: int) -> str:
        """Create diagonal lines pattern."""
        elements = []
        num_lines = 15
        
        for i in range(num_lines):
            x1 = width * i / num_lines
            y1 = 0
            x2 = x1 + self._seeded_random(seed, i) * 100 - 50
            y2 = height
            color = self.palette[i % len(self.palette)]
            stroke_width = 2 + self._seeded_random(seed, i + 100) * 4
            
            elements.append(
                f'<line x1="{x1:.1f}" y1="{y1}" x2="{x2:.1f}" y2="{y2}" '
                f'stroke="{color}" stroke-width="{stroke_width:.1f}" opacity="0.6"/>'
            )
        
        return self._wrap_svg(elements, width, height)
    
    def _create_hexagon_pattern(self, seed: int, width: int, height: int) -> str:
        """Create hexagonal pattern."""
        elements = []
        hex_size = 25
        
        for row in range(3):
            for col in range(15):
                cx = col * hex_size * 1.7 + (row % 2) * hex_size * 0.85
                cy = row * hex_size * 1.5 + height / 4
                
                if cx > width:
                    continue
                
                points = []
                for angle in range(6):
                    a = math.pi / 3 * angle + math.pi / 6
                    px = cx + hex_size * 0.8 * math.cos(a)
                    py = cy + hex_size * 0.8 * math.sin(a)
                    points.append(f"{px:.1f},{py:.1f}")
                
                color = self.palette[(row + col) % len(self.palette)]
                opacity = 0.2 + self._seeded_random(seed, row * 15 + col) * 0.4
                
                elements.append(
                    f'<polygon points="{" ".join(points)}" '
                    f'fill="{color}" opacity="{opacity:.2f}" stroke="{color}" stroke-width="1"/>'
                )
        
        return self._wrap_svg(elements, width, height)
    
    def _create_wave_pattern(self, seed: int, width: int, height: int) -> str:
        """Create flowing wave pattern."""
        elements = []
        num_waves = 4
        
        for w in range(num_waves):
            points = []
            amplitude = 15 + self._seeded_random(seed, w) * 20
            frequency = 0.02 + self._seeded_random(seed, w + 10) * 0.02
            phase = self._seeded_random(seed, w + 20) * math.pi * 2
            base_y = height * (w + 1) / (num_waves + 1)
            
            for x in range(0, width + 1, 5):
                y = base_y + amplitude * math.sin(frequency * x + phase)
                points.append(f"{x},{y:.1f}")
            
            color = self.palette[w % len(self.palette)]
            
            elements.append(
                f'<polyline points="{" ".join(points)}" '
                f'fill="none" stroke="{color}" stroke-width="3" opacity="0.7"/>'
            )
        
        return self._wrap_svg(elements, width, height)
    
    def _create_dots_pattern(self, seed: int, width: int, height: int) -> str:
        """Create scattered dots pattern."""
        elements = []
        num_dots = 50
        
        for i in range(num_dots):
            cx = self._seeded_random(seed, i) * width
            cy = self._seeded_random(seed, i + 100) * height
            r = 3 + self._seeded_random(seed, i + 200) * 8
            color = self.palette[i % len(self.palette)]
            opacity = 0.3 + self._seeded_random(seed, i + 300) * 0.5
            
            elements.append(
                f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" '
                f'fill="{color}" opacity="{opacity:.2f}"/>'
            )
        
        return self._wrap_svg(elements, width, height)
    
    def _wrap_svg(self, elements: List[str], width: int, height: int) -> str:
        """Wrap SVG elements in proper SVG container."""
        svg = (
            f'<svg xmlns="http://www.w3.org/2000/svg" '
            f'viewBox="0 0 {width} {height}" '
            f'width="100%" '
            f'height="{height}px" '
            f'preserveAspectRatio="xMidYMid slice">'
            f'{"".join(elements)}'
            f'</svg>'
        )
        return svg


# =============================================================================
# MARKDOWN TO HTML CONVERTER WITH SMART FEATURES
# =============================================================================

class IntelligentMarkdownConverter:
    """
    Converts Markdown to HTML with intelligent typographic features:
    - Drop caps for chapter openings
    - Pull quotes
    - Smart image placement
    - SVG diagram generation
    - Table styling
    - Sidebar detection
    """
    
    def __init__(self, image_service=None, viz_service=None, output_dir='output'):
        self.image_counter = 0
        self.table_counter = 0
        self.figure_counter = 0
        self.image_service = image_service
        self.viz_service = viz_service
        self.output_dir = output_dir
    
    def convert(self, markdown: str, chapter_num: int = 1) -> str:
        """Convert markdown to HTML with intelligent formatting."""
        # Reset counters for each chapter
        self.figure_counter = 0
        self.table_counter = 0
        
        text = markdown
        
        # Process in order (order matters!)
        html = self._convert_diagrams(text, chapter_num)  # Process diagrams first
        html = self._convert_images(html, chapter_num)
        html = self._convert_tables(html, chapter_num)
        html = self._convert_pull_quotes(html)
        html = self._convert_sidebars(html)
        html = self._convert_headings(html)
        html = self._convert_emphasis(html)
        html = self._convert_paragraphs(html)
        html = self._add_drop_cap_to_first_paragraph(html)
        
        return html
    
    def _convert_headings(self, text: str) -> str:
        """Convert markdown headings to HTML with proper formatting."""
        
        # Remove duplicate/weird heading patterns that break formatting
        # Pattern 1: Remove bold heading that duplicates previous heading
        text = re.sub(
            r'(^#+\s+[^\n]+)\n+^\*\*[^*]+\*\*\s*$',
            r'\1',
            text,
            flags=re.MULTILINE
        )
        
        # Pattern 3: Remove standalone bold lines that match a preceding heading
        text = re.sub(
            r'\n\*\*([^*\n]+)\*\*\n(?=\n)',
            r'\n',
            text
        )
        
        # Pattern 4: Remove H3 bold headings entirely (they're usually duplicates)
        text = re.sub(
            r'^###\s*\*\*([^*]+)\*\*\s*$',
            r'',
            text,
            flags=re.MULTILINE
        )
        
        # Pattern 5: Remove consecutive duplicate lines
        lines = text.split('\n')
        cleaned_lines = []
        prev_line_clean = ''
        for line in lines:
            # Normalize line for comparison (strip markdown, numbers, whitespace)
            line_clean = re.sub(r'^[#\s\d\.\*]+', '', line).strip().lower()
            if line_clean != prev_line_clean or not line_clean:
                cleaned_lines.append(line)
                if line_clean:  # Only update prev if non-empty
                    prev_line_clean = line_clean
        text = '\n'.join(cleaned_lines)
        
        # H1 (Section titles) - clean, simple formatting
        text = re.sub(
            r'^# (.+)$',
            r'<h1 class="section-heading">\1</h1>',
            text,
            flags=re.MULTILINE
        )
        
        # H2 (Major sections) - strip numbering
        text = re.sub(
            r'^## (?:\d+\.)?\s*(.+)$',
            r'<h2 class="subsection-heading">\1</h2>',
            text,
            flags=re.MULTILINE
        )
        
        # H3 (Subsections) - strip numbering and bold markers
        text = re.sub(
            r'^### (?:\d+\.\d+\.?)?\s*\*?\*?([^*]+?)\*?\*?\s*$',
            r'<h3 class="subsection-heading">\1</h3>',
            text,
            flags=re.MULTILINE
        )
        
        # H4 (Sub-subsections) - strip numbering
        text = re.sub(
            r'^#### (?:\d+\.\d+\.\d+\.?)?\s*(.+)$',
            r'<h4 class="subsubsection-heading">\1</h4>',
            text,
            flags=re.MULTILINE
        )
        
        return text
    
    def _convert_emphasis(self, text: str) -> str:
        """Convert bold, italic, code."""
        # Bold
        text = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', text)
        # Italic
        text = re.sub(r'\*(.+?)\*', r'<em>\1</em>', text)
        # Code
        text = re.sub(r'`(.+?)`', r'<code>\1</code>', text)
        return text
    
    def _convert_paragraphs(self, text: str) -> str:
        """Wrap paragraphs in <p> tags, properly handling indentation."""
        lines = text.split('\n')
        result = []
        in_special_block = False
        prev_was_heading = False
        
        for line in lines:
            stripped = line.strip()
            
            # Track special blocks
            if '<pre' in line or '<figure' in line or '<table' in line or '<aside' in line or '<blockquote' in line:
                in_special_block = True
            if '</pre>' in line or '</figure>' in line or '</table>' in line or '</aside>' in line or '</blockquote>' in line:
                result.append(line)
                in_special_block = False
                prev_was_heading = False
                continue
            
            if in_special_block:
                result.append(line)
                continue
            
            # Track headings
            if stripped.startswith('<h'):
                prev_was_heading = True
                result.append(line)
                continue
            
            # Skip empty lines
            if not stripped:
                result.append('')
                prev_was_heading = False
                continue
            
            # Skip if already HTML
            if stripped.startswith('<'):
                result.append(line)
                prev_was_heading = False
                continue
            
            # Add paragraph with proper class for text-indent
            if prev_was_heading:
                # First paragraph after heading - no indent
                result.append(f'<p class="first-paragraph">{stripped}</p>')
                prev_was_heading = False
            else:
                # Subsequent paragraphs get indent
                result.append(f'<p>{stripped}</p>')
        
        return '\n'.join(result)
    
    def _generate_css_diagram(self, description: str, figure_num: str) -> str:
        """Generate a beautiful CSS-styled HTML diagram based on description.
        Pure HTML/CSS - no external images needed."""
        desc_lower = description.lower()
        
        # Determine diagram type and create appropriate CSS-styled HTML
        if any(w in desc_lower for w in ['bridge', 'connect', 'link', 'integration']):
            return (
                '<div class="diagram-framework">'
                '<div class="diagram-title">Integration Framework</div>'
                '<div class="diagram-row">'
                '<div class="diagram-box box-primary">System A<br><small>(Indigenous)</small></div>'
                '<div class="diagram-arrow">⟷</div>'
                '<div class="diagram-box box-secondary">Bridge<br><small>(Integration)</small></div>'
                '<div class="diagram-arrow">⟷</div>'
                '<div class="diagram-box box-primary">System B<br><small>(External)</small></div>'
                '</div>'
                '<div class="diagram-connector">↓</div>'
                '<div class="diagram-box box-accent" style="max-width: 300px; margin: 0 auto;">Integrated Output</div>'
                '</div>'
            )
        elif any(w in desc_lower for w in ['cycle', 'circle', 'loop', 'iterative']):
            return (
                '<div class="diagram-framework">'
                '<div class="diagram-title">Cyclical Process</div>'
                '<div class="diagram-cycle">'
                '<div class="cycle-item">Stage 1<br><small>Plan</small></div>'
                '<div class="cycle-arrow">→</div>'
                '<div class="cycle-item">Stage 2<br><small>Act</small></div>'
                '<div class="cycle-arrow">↓</div>'
                '</div>'
                '<div class="diagram-cycle">'
                '<div class="cycle-item">Stage 4<br><small>Improve</small></div>'
                '<div class="cycle-arrow">←</div>'
                '<div class="cycle-item">Stage 3<br><small>Observe</small></div>'
                '<div class="cycle-arrow">↑</div>'
                '</div>'
                '</div>'
            )
        elif any(w in desc_lower for w in ['hierarchy', 'org', 'tree', 'structure']):
            return (
                '<div class="diagram-framework">'
                '<div class="diagram-title">Hierarchical Structure</div>'
                '<div class="diagram-box box-accent" style="max-width: 200px; margin: 0 auto;">Top Level<br><small>(Strategic)</small></div>'
                '<div class="diagram-connector">↓</div>'
                '<div class="diagram-row">'
                '<div class="diagram-box box-primary">Branch A<br><small>Tactical</small></div>'
                '<div class="diagram-box box-primary">Branch B<br><small>Tactical</small></div>'
                '<div class="diagram-box box-primary">Branch C<br><small>Tactical</small></div>'
                '</div>'
                '<div class="diagram-connector">↓</div>'
                '<div class="diagram-row">'
                '<div class="diagram-box box-light">Unit 1</div>'
                '<div class="diagram-box box-light">Unit 2</div>'
                '<div class="diagram-box box-light">Unit 3</div>'
                '</div>'
                '</div>'
            )
        elif any(w in desc_lower for w in ['flow', 'process', 'step', 'method']):
            return (
                '<div class="diagram-framework">'
                '<div class="diagram-title">Process Flow</div>'
                '<div class="diagram-row">'
                '<div class="diagram-box box-primary">Input<br><small>Data</small></div>'
                '<div class="diagram-arrow">→</div>'
                '<div class="diagram-box box-secondary">Process<br><small>Method</small></div>'
                '<div class="diagram-arrow">→</div>'
                '<div class="diagram-box box-secondary">Analysis<br><small>Review</small></div>'
                '<div class="diagram-arrow">→</div>'
                '<div class="diagram-box box-accent">Output<br><small>Result</small></div>'
                '</div>'
                '</div>'
            )
        elif any(w in desc_lower for w in ['framework', 'model', 'concept']):
            return (
                '<div class="diagram-framework">'
                '<div class="diagram-title">Conceptual Framework</div>'
                '<div class="diagram-row">'
                '<div class="diagram-box box-primary">Context<br><small>(External)</small></div>'
                '<div class="diagram-arrow">→</div>'
                '<div class="diagram-box box-accent">Core Theory</div>'
                '<div class="diagram-arrow">←</div>'
                '<div class="diagram-box box-primary">Inputs<br><small>(Internal)</small></div>'
                '</div>'
                '<div class="diagram-connector">↓</div>'
                '<div class="diagram-box box-secondary" style="max-width: 400px; margin: 0 auto;">Application<br><small>(Practice & Outcomes)</small></div>'
                '</div>'
            )
        elif any(w in desc_lower for w in ['layer', 'stack', 'level', 'tier']):
            return f'''
    <div class="diagram-framework">
        <div class="diagram-title">Layered Model</div>
        <div class="diagram-layers">
            <div class="layer-item layer-4">Layer 4: Outcomes<br><small>Impact & Sustainability</small></div>
            <div class="layer-item layer-3">Layer 3: Processes<br><small>Methods & Procedures</small></div>
            <div class="layer-item layer-2">Layer 2: Resources<br><small>Inputs & Capabilities</small></div>
            <div class="layer-item layer-1">Layer 1: Foundation<br><small>Principles & Values</small></div>
        </div>
    </div>'''
        elif any(w in desc_lower for w in ['compare', 'contrast', 'versus', 'vs']):
            return f'''
    <div class="diagram-framework">
        <div class="diagram-title">Comparative Analysis</div>
        <div class="diagram-row">
            <div class="diagram-box box-primary">
                <strong>Approach A</strong><br>
                <small>• Feature 1<br>• Feature 2<br>• Feature 3</small>
            </div>
            <div class="diagram-vs">VS</div>
            <div class="diagram-box box-secondary">
                <strong>Approach B</strong><br>
                <small>• Feature 1<br>• Feature 2<br>• Feature 3</small>
            </div>
        </div>
        <div class="diagram-connector">↓</div>
        <div class="diagram-box box-accent" style="max-width: 200px; margin: 0 auto;">Synthesis</div>
    </div>'''
        elif any(w in desc_lower for w in ['epistemolog', 'ontolog', 'paradigm']):
            return f'''
    <div class="diagram-framework">
        <div class="diagram-title">Philosophical Foundations</div>
        <table class="diagram-table">
            <tr><th>Ontology</th><th>Epistemology</th><th>Methodology</th></tr>
            <tr><td class="box-primary">Realism</td><td class="box-secondary">Positivism</td><td class="box-accent">Quantitative</td></tr>
            <tr><td class="box-primary">Relativism</td><td class="box-secondary">Interpretivism</td><td class="box-accent">Qualitative</td></tr>
            <tr><td class="box-primary">Critical Realism</td><td class="box-secondary">Critical Theory</td><td class="box-accent">Mixed Methods</td></tr>
        </table>
    </div>'''
        elif any(w in desc_lower for w in ['research', 'methodology', 'study']):
            return f'''
    <div class="diagram-framework">
        <div class="diagram-title">Research Methodology</div>
        <div class="diagram-row">
            <div class="diagram-box box-primary">Design<br><small>RQ & Objectives</small></div>
            <div class="diagram-arrow">→</div>
            <div class="diagram-box box-secondary">Collection<br><small>Data & Instruments</small></div>
            <div class="diagram-arrow">→</div>
            <div class="diagram-box box-secondary">Analysis<br><small>Stats & Qual</small></div>
            <div class="diagram-arrow">→</div>
            <div class="diagram-box box-accent">Findings<br><small>Conclusions</small></div>
        </div>
    </div>'''
        else:
            # Generic academic diagram
            return f'''
    <div class="diagram-framework">
        <div class="diagram-title">Conceptual Model</div>
        <div class="diagram-box box-accent" style="max-width: 280px; margin: 0 auto;">Main Concept<br><small>(Central Theme)</small></div>
        <div class="diagram-connector">↓</div>
        <div class="diagram-row">
            <div class="diagram-box box-primary">Component A</div>
            <div class="diagram-box box-primary">Component B</div>
            <div class="diagram-box box-primary">Component C</div>
        </div>
        <div class="diagram-connector">↓</div>
        <div class="diagram-box box-secondary" style="max-width: 200px; margin: 0 auto;">Outcomes</div>
    </div>'''
    
    def _shorten_caption(self, text: str, max_length: int = 80) -> str:
        """Shorten a caption to a reasonable length."""
        # Remove common prefixes
        text = re.sub(r'^(A |An |The |A conceptual |A diagram |A visual |An? illustration |Image showing )', '', text, flags=re.IGNORECASE)
        text = re.sub(r'\s+', ' ', text).strip()
        
        # If still too long, truncate intelligently
        if len(text) > max_length:
            # Try to cut at a sentence or phrase boundary
            shortened = text[:max_length]
            # Find last good break point
            for sep in ['. ', ', ', ' - ', ': ', ' ']:
                idx = shortened.rfind(sep)
                if idx > max_length // 2:
                    return shortened[:idx].rstrip('.,;:') + '...'
            return shortened.rstrip('.,;:') + '...'
        return text
    
    def _convert_images(self, text: str, chapter_num: int) -> str:
        """Convert [IMAGE: description] to proper figure elements with CSS diagram and matching caption."""
        def replace_image(match):
            self.figure_counter += 1
            description = match.group(1).strip()
            css_class = 'figure-diagram'
            figure_label = f"Figure Section {chapter_num}.{self.figure_counter}"
            diagram_html = self._generate_css_diagram(description, figure_label)
            # Always use the same description for caption and diagram title
            caption_text = self._shorten_caption(description, 60)
            return f'''<figure class="{css_class}">
    {diagram_html}
    <figcaption>{figure_label}: {caption_text}</figcaption>
</figure>'''
        return re.sub(r'\[IMAGE:\s*([^\]]+)\]', replace_image, text)
    
    def _convert_diagrams(self, text: str, chapter_num: int) -> str:
        """Convert [DIAGRAM: type: description] and specialized tags to clean Python/SVG figures."""
        # Initialize CleanDiagramService if not already done
        if not hasattr(self, 'diagram_service'):
            try:
                diagram_module = flexible_import('clean_diagram_service')
                CleanDiagramService = getattr(diagram_module, 'CleanDiagramService')
                DiagramType = getattr(diagram_module, 'DiagramType')
                self.diagram_service = CleanDiagramService(output_dir=self.output_dir)
            except Exception as e:
                print(f"⚠️ Failed to initialize CleanDiagramService: {e}")
                self.diagram_service = None
        
        def replace_diagram(match):
            self.figure_counter += 1
            full_match = match.group(1).strip()
            
            # Parse diagram type and description
            if ':' in full_match:
                parts = full_match.split(':', 1)
                diagram_type = parts[0].strip().lower()
                description = parts[1].strip()
            else:
                diagram_type = 'flowchart'
                description = full_match
            
            # ALL diagrams float for better space economy
            # Alternate left and right
            float_right = self.figure_counter % 2 == 1
            css_class = 'figure-float-right-large' if float_right else 'figure-float-left-large'
            
            # Generate diagram using CleanDiagramService
            diagram_html = ''
            if self.diagram_service:
                try:
                    diagram_module = flexible_import('clean_diagram_service')
                    DiagramType = getattr(diagram_module, 'DiagramType')
                    
                    # Map string types to DiagramType enum
                    type_map = {
                        'flowchart': DiagramType.FLOWCHART,
                        'flow': DiagramType.FLOWCHART,
                        'process': DiagramType.PROCESS,
                        'timeline': DiagramType.TIMELINE,
                        'hierarchy': DiagramType.HIERARCHY,
                        'pyramid': DiagramType.HIERARCHY,
                        'org': DiagramType.FRAMEWORK,
                        'orgchart': DiagramType.FRAMEWORK,
                        'framework': DiagramType.FRAMEWORK,
                        'cycle': DiagramType.CYCLE,
                        'venn': DiagramType.COMPARISON,
                        'matrix': DiagramType.COMPARISON,
                        'comparison': DiagramType.COMPARISON,
                    }
                    
                    dtype = type_map.get(diagram_type, DiagramType.FLOWCHART)
                    diagram_path = self.diagram_service.create_diagram(description, dtype, save=True)
                    
                    if diagram_path and os.path.exists(diagram_path):
                        abs_path = os.path.abspath(diagram_path)
                        diagram_html = f'<img src="file://{abs_path}" alt="{description}" class="diagram-svg" />'
                except Exception as e:
                    print(f"      ⚠️ Clean diagram generation failed: {e}")
            
            if not diagram_html:
                diagram_html = f'<div class="figure-placeholder">[Diagram: {description}]</div>'
            
            # Extract explicit figure number if provided
            import re
            explicit_num = None
            caption_text = description
            
            fig_pattern = r'(?:Figure|Fig\.?)\s+(\d+\.\d+):?\s*(.+)'
            match = re.match(fig_pattern, description, re.IGNORECASE)
            if match:
                explicit_num = match.group(1)
                caption_text = match.group(2).strip()
            else:
                num_pattern = r'^(\d+\.\d+):?\s*(.+)'
                match = re.match(num_pattern, description)
                if match:
                    explicit_num = match.group(1)
                    caption_text = match.group(2).strip()
            
            if explicit_num:
                figure_label = f"Figure {explicit_num}"
            else:
                figure_label = f"Figure {chapter_num}.{self.figure_counter}"
            
            return f'''<figure class="{css_class} diagram-figure">
    {diagram_html}
    <figcaption>{figure_label}: {caption_text}</figcaption>
</figure>'''
        
        # Pattern for [DIAGRAM: type: description]
        text = re.sub(r'\[DIAGRAM:\s*([^\]]+)\]', replace_diagram, text)
        
        # Also support direct type tags: [FLOWCHART:...], [TIMELINE:...], [CYCLE:...], etc.
        direct_types = ['FLOWCHART', 'TIMELINE', 'HIERARCHY', 'PYRAMID', 'FRAMEWORK', 
                        'CYCLE', 'COMPARISON', 'PROCESS']
        for dtype in direct_types:
            pattern = rf'\[{dtype}:\s*([^\]]+)\]'
            def make_replacer(diagram_type):
                def replacer(match):
                    self.figure_counter += 1
                    description = match.group(1).strip()
                    
                    # Float diagrams alternating left/right
                    float_right = self.figure_counter % 2 == 1
                    css_class = 'figure-float-right-large' if float_right else 'figure-float-left-large'
                    
                    diagram_html = ''
                    if self.diagram_service:
                        try:
                            diagram_module = flexible_import('clean_diagram_service')
                            DiagramType = getattr(diagram_module, 'DiagramType')
                            type_map = {
                                'FLOWCHART': DiagramType.FLOWCHART,
                                'TIMELINE': DiagramType.TIMELINE,
                                'HIERARCHY': DiagramType.HIERARCHY,
                                'PYRAMID': DiagramType.HIERARCHY,
                                'FRAMEWORK': DiagramType.FRAMEWORK,
                                'CYCLE': DiagramType.CYCLE,
                                'COMPARISON': DiagramType.COMPARISON,
                                'PROCESS': DiagramType.PROCESS,
                            }
                            dt = type_map.get(diagram_type, DiagramType.FLOWCHART)
                            diagram_path = self.diagram_service.create_diagram(description, dt, save=True)
                            if diagram_path and os.path.exists(diagram_path):
                                abs_path = os.path.abspath(diagram_path)
                                diagram_html = f'<img src="file://{abs_path}" alt="{description}" class="diagram-svg" />'
                        except Exception as e:
                            print(f"      ⚠️ Clean diagram generation failed: {e}")
                    
                    if not diagram_html:
                        diagram_html = f'<div class="figure-placeholder">[Diagram: {description}]</div>'
                    
                    return f'''<figure class="{css_class} diagram-figure">
    {diagram_html}
    <figcaption>Figure {chapter_num}.{self.figure_counter}: {description}</figcaption>
</figure>'''
                return replacer
            text = re.sub(pattern, make_replacer(dtype), text, flags=re.IGNORECASE)
        
        return text

    def _generate_css_diagram(self, description: str, title: str) -> str:
        """
        Generate a CSS-based fallback diagram or route to CleanDiagramService.
        Restored to fix AttributeError crash.
        """
        # Try to use the robust CleanDiagramService first
        if hasattr(self, 'diagram_service') and self.diagram_service:
            try:
                # Infer type from description
                dtype = 'flowchart'
                lower_desc = description.lower()
                if 'cycle' in lower_desc: dtype = 'cycle'
                elif 'framework' in lower_desc: dtype = 'framework'
                elif 'timeline' in lower_desc: dtype = 'timeline'
                elif 'clash' in lower_desc or 'vs' in lower_desc: dtype = 'comparison'
                
                # Dynamic import to avoid circular dependency
                diagram_module = flexible_import('clean_diagram_service')
                CleanDiagramService = getattr(diagram_module, 'CleanDiagramService')
                DiagramType = getattr(diagram_module, 'DiagramType')
                
                type_map = {
                    'flowchart': DiagramType.FLOWCHART,
                    'cycle': DiagramType.CYCLE,
                    'framework': DiagramType.FRAMEWORK,
                    'timeline': DiagramType.TIMELINE,
                    'comparison': DiagramType.COMPARISON
                }
                
                enum_type = type_map.get(dtype, DiagramType.FLOWCHART)
                # Create diagram
                path = self.diagram_service.create_diagram(description, enum_type, save=True)
                if path and os.path.exists(path):
                    abs_path = os.path.abspath(path)
                    return f'<img src="file://{abs_path}" alt="{description}" class="diagram-svg" />'
            except Exception as e:
                print(f"      ⚠️ CSS Diagram fallback failed: {e}")

        # True Fallback: Colorful CSS Box
        return f'''
        <div class="css-diagram-box" style="border: 2px solid #2c5282; padding: 20px; border-radius: 8px; background: #ebf8ff; text-align: center;">
            <h4 style="color: #2a4365; margin-top: 0;">{title}</h4>
            <p style="font-style: italic; color: #4a5568;">{description}</p>
        </div>
        '''
    
    def _convert_tables(self, text: str, chapter_num: int) -> str:
        """Convert markdown tables to styled HTML tables."""
        lines = text.split('\n')
        result = []
        i = 0
        
        while i < len(lines):
            line = lines[i]
            
            # Detect table start
            if line.strip().startswith('|') and '|' in line[1:]:
                self.table_counter += 1
                table_lines = []
                
                # Collect all table lines
                while i < len(lines) and lines[i].strip().startswith('|'):
                    table_lines.append(lines[i])
                    i += 1
                
                # Parse and convert table
                result.append(self._parse_table(table_lines, chapter_num))
                continue
            
            result.append(line)
            i += 1
        
        return '\n'.join(result)
    
    def _parse_table(self, lines: List[str], chapter_num: int) -> str:
        """Parse markdown table lines into HTML table with random style."""
        import random
        rows = []
        is_header = True
        caption_text = None
        seen_captions = set()  # Track seen captions to avoid duplicates
        
        for idx, line in enumerate(lines):
            # Skip separator line
            if re.match(r'^\|[\s\-:|]+\|$', line.strip()):
                is_header = False
                continue
            
            cells = [c.strip() for c in line.strip('|').split('|')]
            
            # Check if this row is a caption-like row (single cell starting with Table)
            if len(cells) == 1:
                cell_text = cells[0].strip()
                # Check if it looks like a table caption
                if re.match(r'^Table\s+\d+', cell_text, re.IGNORECASE):
                    # Only use first unique caption
                    if cell_text not in seen_captions:
                        caption_text = cell_text
                        seen_captions.add(cell_text)
                    continue  # Skip this row either way (duplicate or first)
            
            # Skip rows that are just "Table X.Y" without more content
            if len(cells) >= 1 and re.match(r'^Table\s+\d+\.?\d*$', cells[0], re.IGNORECASE):
                continue
            
            rows.append((cells, is_header))
            is_header = False
        
        # Pick a random table style for variety
        style_num = random.randint(1, 5)
        table_class = f'styled-table table-style-{style_num}'
        html = f'<table class="{table_class}">\n'
        
        # Always use the formatter's table counter for consistent sequential numbering
        # Extract just the descriptive part of caption (ignore source numbering like "Table 1.1:")
        caption_description = ""
        if caption_text:
            # Remove any "Table X.Y:" prefix and get just the description
            cleaned = re.sub(r'^Table\s+\d+(\.\d+)?:?\s*', '', caption_text, flags=re.IGNORECASE).strip()
            caption_description = cleaned[:80] if cleaned else ""
        
        # Generate proper sequential table number, always use 'Section' not 'Chapter'
        # Only add caption if there's actual descriptive content
        if caption_description:
            html += f'<caption>Table Section {chapter_num}.{self.table_counter}: {caption_description}</caption>\n'
        
        for cells, is_header in rows:
            tag = 'th' if is_header else 'td'
            html += '<tr>'
            for cell in cells:
                html += f'<{tag}>{cell}</{tag}>'
            html += '</tr>\n'
        
        html += '</table>'
        return html
    
    def _convert_pull_quotes(self, text: str) -> str:
        """Convert > blockquotes to styled pull quotes."""
        def replace_quote(match):
            quote_text = match.group(1).strip()
            # Remove leading > from each line
            quote_text = re.sub(r'^>\s*', '', quote_text, flags=re.MULTILINE)
            return f'<blockquote class="pull-quote">{quote_text}</blockquote>'
        
        return re.sub(r'^((?:>.*\n?)+)', replace_quote, text, flags=re.MULTILINE)
    
    def _convert_sidebars(self, text: str) -> str:
        """Convert [SIDEBAR: title] ... [/SIDEBAR] to styled sidebars."""
        pattern = r'\[SIDEBAR:\s*([^\]]+)\](.*?)\[/SIDEBAR\]'
        
        def replace_sidebar(match):
            title = match.group(1).strip()
            content = match.group(2).strip()
            return f'''<aside class="sidebar">
    <div class="sidebar-title">{title}</div>
    <div class="sidebar-content">{content}</div>
</aside>'''
        
        return re.sub(pattern, replace_sidebar, text, flags=re.DOTALL)
    
    def _add_drop_cap_to_first_paragraph(self, html: str) -> str:
        """Add drop cap styling to the first paragraph."""
        # Find first <p> tag and extract first word to make drop cap
        match = re.search(r'<p>([^<])', html)
        if match:
            first_char = match.group(1)
            # Replace first <p> with drop cap markup
            return re.sub(
                r'<p>(.)',
                lambda m: f'<p class="first-paragraph"><span class="drop-cap">{first_char}</span>' if m.group(1) == first_char else m.group(0),
                html,
                count=1
            )
        return html


# =============================================================================
# CSS STYLES - Professional Book Typography
# =============================================================================

BOOK_CSS = '''
/* Decorative Page Borders */
.page-border-1 { border: 8px solid #3182ce; border-radius: 32px; box-shadow: 0 0 24px #bee3f8; padding: 24px 32px; margin: 24px 0; background: #f5faff; }
.page-border-2 { border: 8px double #38a169; border-radius: 40px 8px 40px 8px; box-shadow: 0 0 18px #c6f6d5; padding: 24px 32px; margin: 24px 0; background: #f0fff4; }
.page-border-3 { border: 10px groove #805ad5; border-radius: 16px; box-shadow: 0 0 32px #e9d8fd; padding: 28px 36px; margin: 28px 0; background: #faf5ff; }
.page-border-4 { border: 8px dashed #d69e2e; border-radius: 24px; box-shadow: 0 0 16px #fefcbf; padding: 20px 28px; margin: 20px 0; background: #fffbea; }
.page-border-5 { border: 8px solid #e53e3e; border-radius: 32px 8px 32px 8px; box-shadow: 0 0 24px #fed7d7; padding: 24px 32px; margin: 24px 0; background: #fff5f5; }

/* Pull Quotes */
.pull-quote { font-size: 1.3em; color: #805ad5; border-left: 6px solid #805ad5; background: #f3e8ff; margin: 2em 0; padding: 1em 2em; font-style: italic; border-radius: 0 24px 24px 0; box-shadow: 2px 2px 12px #e9d8fd; }
.pull-quote strong { color: #d53f8c; }

/* Random Page Backgrounds */
.page-bg-1 { background: linear-gradient(135deg, #f5faff 0%, #bee3f8 100%); }
.page-bg-2 { background: linear-gradient(120deg, #f0fff4 0%, #c6f6d5 100%); }
.page-bg-3 { background: linear-gradient(120deg, #faf5ff 0%, #e9d8fd 100%); }
.page-bg-4 { background: linear-gradient(120deg, #fffbea 0%, #fefcbf 100%); }
.page-bg-5 { background: linear-gradient(120deg, #fff5f5 0%, #fed7d7 100%); }
/* ==========================================================================
   INTELLIGENT BOOK CSS - Professional Typography
   ========================================================================== */

/* --------------------------------------------------------------------------
   PAGE SETUP - A4 with proper margins for binding
   -------------------------------------------------------------------------- */
@page {
    size: A4;
    margin: 1.2cm 0 1.5cm 2.5cm;  /* top right bottom left - right=0 */
    
    @bottom-right {
        content: counter(page);
        font-family: "Times New Roman", Times, serif;
        font-size: 11pt;
        font-weight: bold;
        color: white;
        background-color: #3182ce;
        padding: 5px 12px;
        border-radius: 10px 10px 0 0;
    }
    
    @bottom-center {
        content: none;
    }
}

/* Left pages (even) - page number on right */
@page :left {
    margin: 1.2cm 0 1.5cm 2.5cm;
    
    @top-left {
        content: "{{ book_title }}";
        font-family: "Times New Roman", Times, serif;
        font-size: 8pt;
        font-style: italic;
        color: #999;
    }
    
    @bottom-left {
        content: counter(page);
        font-family: "Times New Roman", Times, serif;
        font-size: 11pt;
        font-weight: bold;
        color: white;
        background-color: #3182ce;
        padding: 5px 12px;
        border-radius: 10px 10px 0 0;
    }
    
    @bottom-center {
        content: none;
    }
    
    @bottom-right {
        content: none;
    }
}

/* Right pages (odd) - page number on right */
@page :right {
    margin: 1.2cm 0 1.5cm 2.5cm;
    
    @top-right {
        content: string(chapter-title);
        font-family: "Times New Roman", Times, serif;
        font-size: 8pt;
        font-style: italic;
        color: #999;
    }
    
    @bottom-right {
        content: counter(page);
        font-family: "Times New Roman", Times, serif;
        font-size: 11pt;
        font-weight: bold;
        color: white;
        background-color: #3182ce;
        padding: 5px 12px;
        border-radius: 10px 10px 0 0;
    }
    
    @bottom-center {
        content: none;
    }
}

/* Chapter opener pages - no header, sink the content */
@page chapter-start {
    @top-left { content: none; }
    @top-right { content: none; }
    @top-center { content: none; }
}

/* --------------------------------------------------------------------------
    BASE TYPOGRAPHY
    -------------------------------------------------------------------------- */
html {
     font-family: "Times New Roman", Times, serif;
}

/* Table Style Variations */
.styled-table { border-collapse: collapse; width: 100%; margin: 1.5em 0; font-size: 1em; min-width: 400px; box-shadow: 0 2px 8px rgba(0,0,0,0.04); border-radius: 8px 8px 6px 6px; overflow: hidden; }
.styled-table th, .styled-table td { padding: 0.7em 1em; border: 1px solid #e0e0e0; text-align: left; }
.styled-table caption { caption-side: top; font-weight: bold; font-size: 1.1em; padding: 0.5em; background: #f5f7fa; color: #222; border-radius: 8px 8px 0 0; }
.styled-table tr:nth-child(even) { background: #f9fafb; }
.styled-table tr:nth-child(odd) { background: #f3f4f6; }
.styled-table th { background: #3182ce; color: #fff; letter-spacing: 0.03em; }

/* Table color themes (randomly assign in Python for each table) */
.table-style-1 th { background: #3182ce; color: #fff; }
.table-style-1 caption { background: #e3f0ff; color: #1a365d; }
.table-style-2 th { background: #38a169; color: #fff; }
.table-style-2 caption { background: #e6fffa; color: #22543d; }
.table-style-3 th { background: #d69e2e; color: #fff; }
.table-style-3 caption { background: #fffbea; color: #744210; }
.table-style-4 th { background: #805ad5; color: #fff; }
.table-style-4 caption { background: #f3e8ff; color: #322659; }
.table-style-5 th { background: #e53e3e; color: #fff; }
.table-style-5 caption { background: #ffeaea; color: #742a2a; }

/* Table highlight/box for important rows */
.styled-table tr.important { background: #fff9db !important; font-weight: bold; color: #b7791f; }
.styled-table td.highlight { background: #fefcbf; color: #744210; font-weight: bold; }

/* Table border accent for visual pop */
.styled-table { border: 2px solid #3182ce; }
.table-style-2 { border-color: #38a169; }
.table-style-3 { border-color: #d69e2e; }
.table-style-4 { border-color: #805ad5; }
.table-style-5 { border-color: #e53e3e; }
    font-size: 11pt;
    line-height: 1.5;
    color: #1a1a1a;
}

body {
    text-align: justify;
    hyphens: auto;
    -webkit-hyphens: auto;
    -ms-hyphens: auto;
    hyphenate-limit-chars: 6 3 3;
    hyphenate-limit-lines: 2;
    hyphenate-limit-last: always;
    orphans: 2;
    widows: 2;
}

/* --------------------------------------------------------------------------
   HEADINGS - With page break protection
   -------------------------------------------------------------------------- */
h1, h2, h3, h4, h5, h6 {
    font-family: "Times New Roman", Times, serif;
    font-weight: bold;
    page-break-after: avoid;
    break-after: avoid;
    page-break-inside: avoid;
    break-inside: avoid;
    orphans: 4;
    widows: 4;
}

h1.chapter-title {
    font-size: 28pt;
    text-align: center;
    margin-top: 0;
    margin-bottom: 0.5em;
    color: #1a365d;
    string-set: chapter-title content();
}

h1.section-heading {
    font-size: 22pt;
    margin-top: 2em;
    margin-bottom: 1em;
    color: #1a365d;
    border-bottom: 2px solid #3182ce;
    padding-bottom: 0.3em;
    page-break-after: avoid;
    string-set: chapter-title content();
}

h2.section-heading {
    font-size: 16pt;
    margin-top: 1.5em;
    margin-bottom: 0.8em;
    color: #2c5282;
    border-bottom: 1px solid #e2e8f0;
    padding-bottom: 0.2em;
    page-break-after: avoid;
}

h3.subsection-heading {
    font-size: 13pt;
    margin-top: 1.2em;
    margin-bottom: 0.4em;
    color: #3182ce;
}

h4.subsubsection-heading {
    font-size: 11pt;
    margin-top: 1em;
    margin-bottom: 0.3em;
    font-style: italic;
    color: #4a5568;
}

/* --------------------------------------------------------------------------
   PARAGRAPHS
   -------------------------------------------------------------------------- */
p {
    margin-top: 0;
    margin-bottom: 0.6em;  /* Reduced for better space management */
    text-indent: 1.5em;  /* Default indent for all paragraphs */
    page-break-inside: avoid;
}

/* First paragraph - no indent */
p.first-paragraph {
    text-indent: 0 !important;
}

/* First paragraph after heading - no indent */
h1 + p, h2 + p, h3 + p, h4 + p {
    text-indent: 0 !important;
}

/* --------------------------------------------------------------------------
   DROP CAPS
   -------------------------------------------------------------------------- */
.first-paragraph {
    text-indent: 0 !important;
    margin-top: 0;
    margin-bottom: 0.6em;  /* Reduced for better space management */
}

.drop-cap {
    float: left;
    font-size: 3.8em;
    line-height: 3em;
    padding-right: 0.15em;
    padding-top: 0.1em;
    margin-right: 0.05em;
    margin-top: -0.05em;
    color: #1a365d;
    font-weight: bold;
    display: block;
    height: 2.4em;
}

/* --------------------------------------------------------------------------
   CHAPTER OPENER
   -------------------------------------------------------------------------- */
.chapter-opener {
    page: chapter-start;
    page-break-before: right;  /* Always start on right (odd) page */
    break-before: right;
    padding-top: 4cm;  /* Sink the content */
}

.chapter-number {
    font-size: 14pt;
    text-transform: uppercase;
    letter-spacing: 0.3em;
    color: #718096;
    text-align: center;
    margin-bottom: 0.5em;
}

.chapter-art {
    margin: 1em 0 2em 0;
    text-align: center;
}

.chapter-epigraph {
    font-style: italic;
    font-size: 10pt;
    color: #4a5568;
    margin: 2em 3em;
    text-align: right;
    border-right: 3px solid #e2e8f0;
    padding-right: 1em;
}

.chapter-epigraph-author {
    font-style: normal;
    font-weight: bold;
    margin-top: 0.5em;
}

/* --------------------------------------------------------------------------
   FIGURES AND IMAGES
   -------------------------------------------------------------------------- */
figure {
    margin: 0.3em 0 0.4em 0;  /* Tight space management - reduced from 0.6em top, 1em bottom */
    page-break-inside: avoid;
    break-inside: avoid;
    overflow: hidden;
}

.figure-wide {
    width: 50%;
    text-align: center;
    clear: both;
    margin-left: auto;
    margin-right: auto;
}

.figure-wide .figure-placeholder,
.figure-wide img {
    width: 100%;
    max-width: 100%;
    max-height: 300px;
    height: auto;
    display: block;
    margin: 0 auto;
    object-fit: contain;
}

.figure-medium {
    width: 45%;
    text-align: center;
    clear: both;
    margin-left: auto;
    margin-right: auto;
    margin-top: 1em;
    margin-bottom: 1em;
}

.figure-medium .figure-placeholder,
.figure-medium img {
    width: 100%;
    max-height: 250px;
    height: auto;
    display: block;
    margin: 0 auto;
    object-fit: contain;
}

.figure-float-right {
    float: right;
    width: 30%;
    margin: 0.5em 0 0.8em 1em;
    clear: right;
}

.figure-float-right .figure-placeholder,
.figure-float-right img {
    width: 100%;
    max-height: 200px;
    height: auto;
    display: block;
    object-fit: contain;
}

.figure-float-left {
    float: left;
    width: 30%;
    margin: 0.5em 1em 0.8em 0;
    clear: left;
}

.figure-float-left .figure-placeholder,
.figure-float-left img {
    width: 100%;
    max-height: 200px;
    height: auto;
    display: block;
    object-fit: contain;
}

/* Large floats for diagrams/maps - more width */
/* Large floats for diagrams/maps - more width */
.figure-float-right-large {
    float: right;
    width: 65%;
    margin: 0.3em 0 0.6em 0.8em;  /* Reduced margins */
    clear: right;
}

.figure-float-right-large .figure-placeholder,
.figure-float-right-large img {
    width: 100%;
    max-height: 600px;
    height: auto;
    display: block;
    object-fit: contain;
}

.figure-float-left-large {
    float: left;
    width: 65%;
    margin: 0.3em 0.8em 0.6em 0;  /* Reduced margins */
    clear: left;
}

.figure-float-left-large .figure-placeholder,
.figure-float-left-large img {
    width: 100%;
    max-height: 600px;
    height: auto;
    display: block;
    object-fit: contain;
}

/* Legacy support for old figure-float class */
.figure-float {
    float: right;
    width: 30%;
    margin: 0.5em 0 0.8em 1em;
    clear: right;
}

/* Circular images for portraits/profiles */
.figure-circular img {
    border-radius: 50%;
    object-fit: cover;
    border: 3px solid #e2e8f0;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
    background: white;
}

.figure-circular .figure-placeholder {
    border-radius: 50%;
    padding-top: 100%;  /* Make it square */
    position: relative;
    display: flex;
    align-items: center;
    justify-content: center;
    border: 3px solid #e2e8f0;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
}

/* Centered portrait styling - showcases people prominently */
.figure-portrait-center {
    width: 30%;
    margin: 1.5em auto;
    text-align: center;
    clear: both;
    display: block;
}

.figure-portrait-center img {
    width:100%;
    height: auto;
    max-height: 250px;
    border-radius: 50%;
    object-fit: cover;
    border: 4px solid #cbd5e0;
    box-shadow: 0 8px 20px rgba(0, 0, 0, 0.2);
    background: white;
    display: block;
    margin: 0 auto;
}

.figure-portrait-center .figure-placeholder {
    width: 250px;
    height: 250px;
    border-radius: 50%;
    margin: 0 auto;
    display: flex;
    align-items: center;
    justify-content: center;
    border: 4px solid #cbd5e0;
    box-shadow: 0 8px 20px rgba(0, 0, 0, 0.2);
    font-size: 11pt;
    color: #4a5568;
    text-align: center;
    padding: 20px;
}

.figure-portrait-center figcaption {
    margin-top: 1em;
    padding-top: 0.5em;
    font-size: 10pt;
    color: #4a5568;
}

/* Make circular images centered vertically within their float container */
.figure-circular {
    text-align: center;
}

.figure-placeholder {
    background: linear-gradient(135deg, #f7fafc 0%, #edf2f7 100%);
    border: 1px solid #e2e8f0;
    padding: 2em;
    text-align: center;
    color: #718096;
    font-style: italic;
    min-height: 100px;
    box-sizing: border-box;
}

figcaption {
    font-size: 9pt;
    font-style: italic;
    color: #4a5568;
    text-align: center;
    margin-top: 0.2em;
    margin-bottom: 0.2em;
    padding: 0.2em 0.5em;
    background: none;
    display: block;
    clear: both;
}

/* --------------------------------------------------------------------------
   CSS DIAGRAM FRAMEWORK - Beautiful Pure HTML/CSS Diagrams
   -------------------------------------------------------------------------- */
.figure-diagram {
    margin: 1.5em auto;
    page-break-inside: avoid;
    clear: both;
}

.diagram-framework {
    background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%);
    border: 2px solid #e2e8f0;
    border-radius: 12px;
    padding: 0.7em;  /* Reduced padding for tight space */
    margin: 0.2em 0 0.3em 0;  /* Minimal margins */
    box-shadow: 0 2px 6px rgba(0, 0, 0, 0.06);  /* Reduced shadow */
}

.diagram-title {
    font-weight: bold;
    font-size: 12pt;
    color: #1a365d;
    text-align: center;
    margin-bottom: 1em;
    padding-bottom: 0.5em;
    border-bottom: 2px solid #cbd5e0;
    text-transform: uppercase;
    letter-spacing: 0.05em;
}

.diagram-row {
    display: flex;
    justify-content: center;
    align-items: center;
    gap: 0.8em;
    flex-wrap: wrap;
    margin: 0.8em 0;
}

.diagram-box {
    padding: 0.8em 1.2em;
    border-radius: 8px;
    text-align: center;
    font-size: 10pt;
    font-weight: 600;
    min-width: 100px;
    box-shadow: 0 2px 6px rgba(0, 0, 0, 0.12);
    border: none;
}

.diagram-box small {
    font-weight: normal;
    font-size: 8pt;
    opacity: 0.85;
    display: block;
    margin-top: 0.2em;
}

.box-primary {
    background: linear-gradient(135deg, #1a365d 0%, #2c5282 100%);
    color: white;
}

.box-secondary {
    background: linear-gradient(135deg, #059669 0%, #10b981 100%);
    color: white;
}

.box-accent {
    background: linear-gradient(135deg, #7c3aed 0%, #a78bfa 100%);
    color: white;
}

.box-light {
    background: linear-gradient(135deg, #f1f5f9 0%, #e2e8f0 100%);
    color: #334155;
    border: 1px solid #cbd5e0;
}

.diagram-arrow {
    font-size: 18pt;
    color: #4a5568;
    font-weight: bold;
}

.diagram-connector {
    text-align: center;
    font-size: 20pt;
    color: #4a5568;
    margin: 0.3em 0;
}

.diagram-vs {
    font-size: 14pt;
    font-weight: bold;
    color: #dc2626;
    padding: 0 1em;
}

/* Layered Model Styling */
.diagram-layers {
    display: flex;
    flex-direction: column;
    gap: 0;
}

.layer-item {
    padding: 0.8em 1.5em;
    text-align: center;
    font-weight: 600;
    font-size: 10pt;
    color: white;
}

.layer-item small {
    font-weight: normal;
    font-size: 8pt;
    opacity: 0.85;
}

.layer-4 { background: linear-gradient(90deg, #7c3aed 0%, #a78bfa 100%); border-radius: 8px 8px 0 0; }
.layer-3 { background: linear-gradient(90deg, #1a365d 0%, #2c5282 100%); }
.layer-2 { background: linear-gradient(90deg, #059669 0%, #10b981 100%); }
.layer-1 { background: linear-gradient(90deg, #d97706 0%, #f59e0b 100%); border-radius: 0 0 8px 8px; }

/* Cycle Diagram Styling */
.diagram-cycle {
    display: flex;
    justify-content: center;
    align-items: center;
    gap: 0.5em;
    margin: 0.5em 0;
}

.cycle-item {
    background: linear-gradient(135deg, #1a365d 0%, #2c5282 100%);
    color: white;
    padding: 0.6em 1em;
    border-radius: 8px;
    text-align: center;
    font-weight: 600;
    font-size: 9pt;
    min-width: 80px;
}

.cycle-item small {
    font-weight: normal;
    font-size: 8pt;
    opacity: 0.85;
    display: block;
}

.cycle-arrow {
    font-size: 16pt;
    color: #4a5568;
}

/* Diagram Table Styling */
.diagram-table {
    width: 100%;
    border-collapse: collapse;
    margin: 0.5em 0;
}

.diagram-table th {
    background: linear-gradient(135deg, #1a365d 0%, #2c5282 100%);
    color: white;
    padding: 0.6em;
    font-size: 10pt;
    font-weight: bold;
}

.diagram-table td {
    padding: 0.5em;
    text-align: center;
    font-size: 9pt;
    font-weight: 600;
    color: white;
}

/* --------------------------------------------------------------------------
   TABLES - Beautiful Professional Design
   -------------------------------------------------------------------------- */
.styled-table {
    width: 100%;
    border-collapse: collapse;
    margin: 0.8em 0;  /* Reduced margins */
    font-size: 10pt;
    page-break-inside: avoid;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.12);
    border-radius: 8px;
    overflow: hidden;
}

.styled-table caption {
    font-weight: bold;
    font-size: 11pt;
    color: #1a365d;
    margin-bottom: 0.5em;
    text-align: left;
    padding: 0.5em;
    background: transparent;
}

.styled-table thead th {
    background: linear-gradient(135deg, #1a365d 0%, #2c5282 100%);
    color: white;
    padding: 1em 0.8em;
    font-weight: bold;
    text-align: left;
    border: none;
    font-size: 10pt;
    text-transform: uppercase;
    letter-spacing: 0.02em;
}

.styled-table thead th:first-child {
    border-radius: 8px 0 0 0;
}

.styled-table thead th:last-child {
    border-radius: 0 8px 0 0;
}

.styled-table tbody tr {
    border-bottom: 1px solid #e2e8f0;
    transition: background-color 0.15s ease;
}

.styled-table tbody tr:nth-child(even) {
    background-color: #f8fafc;
}

.styled-table tbody tr:nth-child(odd) {
    background-color: #ffffff;
}

.styled-table tbody tr:hover {
    background-color: #edf2f7;
}

.styled-table tbody tr:last-child td:first-child {
    border-radius: 0 0 0 8px;
}

.styled-table tbody tr:last-child td:last-child {
    border-radius: 0 0 8px 0;
}

.styled-table td {
    padding: 0.8em;
    border: none;
    border-right: 1px solid #e2e8f0;
    vertical-align: top;
}

.styled-table td:last-child {
    border-right: none;
}

.styled-table th {
    padding: 0.8em;
}

/* Table Color Variations - Auto-cycle through themes */
.styled-table:nth-of-type(2) thead th {
    background: linear-gradient(135deg, #059669 0%, #10b981 100%); /* Green */
}

.styled-table:nth-of-type(3) thead th {
    background: linear-gradient(135deg, #7c3aed 0%, #a78bfa 100%); /* Purple */
}

.styled-table:nth-of-type(4) thead th {
    background: linear-gradient(135deg, #d97706 0%, #f59e0b 100%); /* Orange */
}

.styled-table:nth-of-type(5) thead th {
    background: linear-gradient(135deg, #dc2626 0%, #f87171 100%); /* Red */
}

/* Prevent row breaking */
table.styled-table tr {
    page-break-inside: avoid;
    break-inside: avoid;
}

/* --------------------------------------------------------------------------
   STUDENT ACTIVITY BOXES
   -------------------------------------------------------------------------- */
.activity-box,
.student-activity {
    margin: 2em 0;
    padding: 1.5em;
    background: linear-gradient(to right, #fff7ed 0%, #ffedd5 100%);
    border: 3px dashed #f97316;
    border-radius: 10px;
    page-break-inside: avoid;
}

.activity-box::before,
.student-activity::before {
    content: "✍️ STUDENT ACTIVITY";
    display: block;
    font-weight: bold;
    color: #ea580c;
    font-size: 12pt;
    margin-bottom: 1em;
    text-transform: uppercase;
    letter-spacing: 1pt;
}

/* --------------------------------------------------------------------------
   CASE STUDY BOXES
   -------------------------------------------------------------------------- */
.case-study {
    margin: 2em 0;
    padding: 1.5em;
    background: linear-gradient(to right, #ede9fe 0%, #ddd6fe 100%);
    border-left: 6px solid #8b5cf6;
    border-radius: 8px;
    page-break-inside: avoid;
}

.case-study::before {
    content: "📋 CASE STUDY: SOUTH SUDAN";
    display: block;
    font-weight: bold;
    color: #6d28d9;
    font-size: 11pt;
    margin-bottom: 1em;
    text-transform: uppercase;
}

/* Enhanced list styling with icons */
ul {
    margin: 1em 0;
    padding-left: 2em;
}

ol {
    margin: 1em 0;
    padding-left: 2em;
}

/* --------------------------------------------------------------------------
   PULL QUOTES
   -------------------------------------------------------------------------- */
blockquote.pull-quote {
    margin: 1.5em 2em;
    padding: 1em 1.5em;
    border-left: 4px solid #3182ce;
    background-color: #f7fafc;
    font-style: italic;
    font-size: 11pt;
    color: #2d3748;
    page-break-inside: avoid;
    break-inside: avoid;
}

/* --------------------------------------------------------------------------
   SIDEBARS
   -------------------------------------------------------------------------- */
aside.sidebar {
    float: right;
    width: 40%;
    margin: 0 0 1em 1.5em;
    padding: 1em;
    background: linear-gradient(180deg, #ebf8ff 0%, #bee3f8 100%);
    border: 1px solid #90cdf4;
    border-radius: 4px;
    font-size: 10pt;
    page-break-inside: avoid;
    break-inside: avoid;
}

.sidebar-title {
    font-weight: bold;
    color: #2c5282;
    margin-bottom: 0.5em;
    font-size: 11pt;
    border-bottom: 1px solid #90cdf4;
    padding-bottom: 0.3em;
}

.sidebar-content {
    color: #2d3748;
}

/* --------------------------------------------------------------------------
   CODE
   -------------------------------------------------------------------------- */
code {
    font-family: "Courier New", Courier, monospace;
    font-size: 10pt;
    background-color: #f7fafc;
    padding: 0.1em 0.3em;
    border-radius: 2px;
    color: #c53030;
}

body {
    font-family: 'Times New Roman', Times, serif;
    font-size: 11pt;
    line-height: 1.6;
    color: #000000;  /* Pure black text */
    text-align: justify;
    hyphens: auto;
    widows: 2;
    orphans: 2;
}

/* --------------------------------------------------------------------------
   HEADINGS - Bold, pure colors
   -------------------------------------------------------------------------- */
h1 {
    font-size: 24pt;
    font-weight: bold;
    color: #0047AB;  /* Pure cobalt blue */
    margin: 0.5em 0 1em 0;
    page-break-after: avoid;
    break-after: avoid;
    text-align: center;
    letter-spacing: 1pt;
}

h2 {
    font-size: 18pt;
    font-weight: bold;
    color: #003DA5;  /* Deep pure blue */
    margin: 1.5em 0 0.75em 0;
    page-break-after: avoid;
    break-after: avoid;
}

h3 {
    font-size: 14pt;
    font-weight: bold;
    color: #003DA5;  /* Deep pure blue */
    margin: 1.25em 0 0.5em 0;
    page-break-after: avoid;
    break-after: avoid;
}

h4 {
    font-size: 12pt;
    font-weight: bold;
    color: #000000;  /* Pure black */
    margin: 1em 0 0.5em 0;
    page-break-after: avoid;
    break-after: avoid;
}

h5, h6 {
    font-size: 11pt;
    font-weight: bold;
    color: #000000;  /* Pure black */
    margin: 0.75em 0 0.5em 0;
    page-break-after: avoid;
    break-after: avoid;
}

/* Links - pure blue */
a {
    color: #0000EE;  /* Pure web blue */
    text-decoration: none;
}

a:hover {
    text-decoration: underline;
}

/* Strong emphasis - pure black, bold */
strong, b {
    font-weight: bold;
    color: #000000;
}

/* Emphasis - pure black, italic */
em, i {
    font-style: italic;
    color: #000000;
}

/* --------------------------------------------------------------------------
   FRONT MATTER
   -------------------------------------------------------------------------- */
.title-page {
    page-break-after: always;
    break-after: always;
    text-align: center;
    padding-top: 30%;
}

.title-page h1 {
    font-size: 36pt;
    color: #1a365d;
    margin-bottom: 0.5em;
}

.title-page .subtitle {
    font-size: 18pt;
    color: #4a5568;
    font-style: italic;
    margin-bottom: 2em;
}

.title-page .author {
    font-size: 16pt;
    color: #2d3748;
    margin-bottom: 3em;
}

.title-page .publisher {
    font-size: 12pt;
    color: #718096;
    position: absolute;
    bottom: 10%;
    width: 100%;
}

.dedication-page {
    page-break-after: always;
    break-after: always;
    text-align: center;
    padding-top: 40%;
    font-style: italic;
    color: #4a5568;
}

/* --------------------------------------------------------------------------
   TABLE OF CONTENTS
   -------------------------------------------------------------------------- */
.toc {
    page-break-after: always;
    break-after: always;
}

.toc h1 {
    text-align: center;
    margin-bottom: 2em;
}

.toc-entry {
    display: flex;
    justify-content: space-between;
    margin: 0.3em 0;
    border-bottom: 1px dotted #cbd5e0;
}

.toc-entry.level-1 {
    font-weight: bold;
    margin-top: 1em;
}

.toc-entry.level-2 {
    padding-left: 1.5em;
    font-size: 10pt;
}

.toc-page-num {
    font-weight: normal;
}

/* --------------------------------------------------------------------------
   BLOCKQUOTES & QUOTES - Educational styling
   -------------------------------------------------------------------------- */
blockquote {
    margin: 1.5em 2em;
    padding: 1em 1.5em;
    border-left: 4px solid #0047AB;  /* Pure blue accent */
    background: #f8f9fa;
    font-style: italic;
    color: #2d3748;
    page-break-inside: avoid;
}

blockquote p {
    margin: 0.5em 0;
}

blockquote cite,
blockquote footer {
    display: block;
    text-align: right;
    font-style: normal;
    font-size: 10pt;
    color: #4a5568;
    margin-top: 0.5em;
}

/* Pull quotes - large emphasized quotes */
.pull-quote {
    width: 40%;
    float: right;
    margin: 1em 0 1em 1.5em;
    padding: 1em;
    border-top: 3px solid #0047AB;
    border-bottom: 3px solid #0047AB;
    font-size: 14pt;
    font-weight: bold;
    font-style: italic;
    color: #0047AB;
    text-align: center;
    line-height: 1.4;
}

/* --------------------------------------------------------------------------
   EDUCATIONAL CALLOUTS - Key concepts, definitions, tips
   -------------------------------------------------------------------------- */

/* Key Concept boxes */
.key-concept,
.callout-key {
    margin: 1.5em 0;
    padding: 1.2em 1.5em;
    background: #e6f3ff;  /* Light blue */
    border-left: 5px solid #0047AB;
    page-break-inside: avoid;
}

.key-concept strong:first-child,
.callout-key strong:first-child {
    color: #0047AB;
    font-size: 11pt;
    text-transform: uppercase;
    letter-spacing: 0.5pt;
    display: block;
    margin-bottom: 0.5em;
}

/* Teaching Note boxes */
.teaching-note,
.callout-note {
    margin: 1.5em 0;
    padding: 1.2em 1.5em;
    background: #fff9e6;  /* Light yellow */
    border-left: 5px solid #d97706;  /* Gold */
    page-break-inside: avoid;
}

.teaching-note::before,
.callout-note::before {
    content: "📝 TEACHING NOTE";
    display: block;
    font-weight: bold;
    color: #d97706;
    font-size: 10pt;
    margin-bottom: 0.5em;
    text-transform: uppercase;
    letter-spacing: 0.5pt;
}

/* Think About This boxes */
.thinking-point,
.callout-think {
    margin: 1.5em 0;
    padding: 1.2em 1.5em;
    background: #f0fdf4;  /* Light green */
    border-left: 5px solid #059669;  /* Green */
    page-break-inside: avoid;
}

.thinking-point::before,
.callout-think::before {
    content: "💭 THINKING POINT";
    display: block;
    font-weight: bold;
    color: #059669;
    font-size: 10pt;
    margin-bottom: 0.5em;
    text-transform: uppercase;
    letter-spacing: 0.5pt;
}

/* Definition boxes */
.definition,
.callout-def {
    margin: 1.5em 0;
    padding: 1em 1.5em;
    background: #fef2f2;  /* Light red/pink */
    border: 2px solid #dc2626;  /* Red */
    border-radius: 8px;
    page-break-inside: avoid;
}

.definition dt,
.definition strong:first-child {
    color: #dc2626;
    font-weight: bold;
    font-size: 11pt;
}

/* Example boxes */
.example,
.callout-example {
    margin: 1.5em 0;
    padding: 1.2em 1.5em;
    background: #faf5ff;  /* Light purple */
    border-left: 5px solid #7c3aed;  /* Purple */
    page-break-inside: avoid;
}

.example::before,
.callout-example::before {
    content: "📌 EXAMPLE";
    display: block;
    font-weight: bold;
    color: #7c3aed;
    font-size: 10pt;
    margin-bottom: 0.5em;
    text-transform: uppercase;
    letter-spacing: 0.5pt;
}

/*, ol {
    margin: 1em 0;
    padding-left: 2em;
}

li {
    margin-bottom: 0.3em;
}

/* Prevent list breaking in awkward places */
li {
    page-break-inside: avoid;
    break-inside: avoid;
}

/* --------------------------------------------------------------------------
   PRINT UTILITIES
   -------------------------------------------------------------------------- */
.page-break {
    page-break-after: always;
    break-after: always;
}

.no-break {
    page-break-inside: avoid;
    break-inside: avoid;
}

.keep-together {
    page-break-inside: avoid;
    break-inside: avoid;
}
'''


# =============================================================================
# HTML TEMPLATE
# =============================================================================

BOOK_HTML_TEMPLATE = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{ metadata.title }}</title>
    <style>
        {{ css }}
    </style>
</head>
<body>
    <!-- Title Page -->
    <div class="title-page">
        <h1>{{ metadata.title }}</h1>
        {% if metadata.subtitle %}
        <div class="subtitle">{{ metadata.subtitle }}</div>
        {% endif %}
        <div class="author">{{ metadata.author }}</div>
        {% if metadata.publisher %}
        <div class="publisher">
            {{ metadata.publisher }}<br>
            {{ metadata.year }}
        </div>
        {% endif %}
    </div>
    
    <!-- Dedication -->
    {% if metadata.dedication %}
    <div class="dedication-page">
        <p>{{ metadata.dedication }}</p>
    </div>
    {% endif %}
    
    <!-- Table of Contents -->
    <div class="toc">
        <h1>Contents</h1>
        {% for chapter in chapters %}
        <div class="toc-entry level-1">
            <span>{{ unit_label }} {{ chapter.number }}: {{ chapter.title }}</span>
            <span class="toc-page-num">...</span>
        </div>
        {% endfor %}
    </div>
    
    <!-- Chapters -->
    {% for chapter in chapters %}
    <section class="chapter-opener" id="chapter-{{ chapter.number }}">
        <div class="chapter-number">{{ unit_label }} {{ chapter.number }}</div>
        
        <!-- Algorithmic Art Header -->
        <div class="chapter-art">
            {{ chapter.art | safe }}
        </div>
        
        <h1 class="chapter-title">{{ chapter.title }}</h1>
        
        {% if chapter.epigraph %}
        <div class="chapter-epigraph">
            "{{ chapter.epigraph }}"
            {% if chapter.epigraph_author %}
            <div class="chapter-epigraph-author">— {{ chapter.epigraph_author }}</div>
            {% endif %}
        </div>
        {% endif %}
        
        <!-- Chapter Content -->
        <div class="chapter-content">
            {{ chapter.html_content | safe }}
        </div>
    </section>
    {% endfor %}
    
</body>
</html>
'''


# =============================================================================
# MAIN BOOK FORMATTER CLASS
# =============================================================================

class IntelligentBookFormatter:
    """
    Main class for generating professionally formatted PDF books.
    
    Features:
    - Typographic intelligence (widow/orphan control, heading protection)
    - Professional chapter openers with algorithmic SVG art
    - Smart image and table placement
    - SVG diagram generation (flowcharts, timelines, frameworks)
    - Running headers/footers with page numbers
    - Drop caps, pull quotes, sidebars
    - Intelligent design selection from multiple professional templates
    """
    
    def __init__(
        self,
        metadata: BookMetadata = None,
        art_style: str = 'academic',
        output_dir: str = 'output',
        image_service = None,
        viz_service = None,
        unit_label: str = "Chapter",
        use_dalle_art: bool = False,
        design_choice: str = None,
        auto_select_design: bool = True
    ):
        self.metadata = metadata or BookMetadata()
        self.output_dir = output_dir
        self.chapters: List[ChapterContent] = []
        self.image_service = image_service
        self.viz_service = viz_service
        self.unit_label = unit_label
        self.use_dalle_art = use_dalle_art
        self.design_choice = design_choice
        self.auto_select_design = auto_select_design
        self.selected_template = None
        
        # Initialize chapter art - DALL-E or SVG
        self.art_generator = None
        if use_dalle_art:
            try:
                from src.chapter_art_dalle import ChapterArtGenerator
                dalle_cache_dir = os.path.join(output_dir, 'dalle_images')
                self.art_generator = ChapterArtGenerator(use_dalle=True, cache_dir=dalle_cache_dir)
                print("✅ DALL-E chapter art enabled")
            except Exception as e:
                print(f"⚠️ DALL-E not available, using SVG: {e}")
                self.art_generator = AlgorithmicArtGenerator(style=art_style)
        else:
            # Use traditional SVG art
            self.art_generator = AlgorithmicArtGenerator(style=art_style)
        
        # Initialize markdown converter with image and visualization services
        self.markdown_converter = IntelligentMarkdownConverter(
            image_service=image_service,
            viz_service=viz_service,
            output_dir=output_dir
        )
        
        os.makedirs(output_dir, exist_ok=True)
        os.makedirs(os.path.join(output_dir, 'diagrams'), exist_ok=True)
        
        # Initialize design selection
        self._initialize_design_system()
        
        # Initialize section-level design intelligence
        self.section_designs_enabled = True
        self.chapter_design_maps = {}  # Maps chapter number to section designs
    
    def _initialize_design_system(self):
        """Initialize design selection system."""
        try:
            from .design_templates import design_library
            from .design_selector import design_selector
            
            self.design_library = design_library
            self.design_selector = design_selector
            
            # Set default template first
            self.selected_template = self.design_library.get_default()
            
            # Auto-select design if enabled
            if self.auto_select_design and self.design_choice is None:
                self._auto_select_design()
            elif self.design_choice:
                # Use specified design
                self.selected_template = self.design_library.get_template(self.design_choice)
                if self.selected_template:
                    print(f"✅ Using design: {self.selected_template.name}")
                else:
                    print(f"⚠️ Design '{self.design_choice}' not found, using default")
            
            if self.selected_template:
                print(f"✅ Design system active: {self.selected_template.name}")
        except ImportError as e:
            print(f"⚠️ Design system not available, using default formatting: {e}")
            self.selected_template = None
    
    def _auto_select_design(self):
        """Automatically select design based on content analysis."""
        if not hasattr(self, 'design_selector'):
            return
        
        # Analyze first chapter content for design selection
        if self.chapters:
            first_chapter = self.chapters[0]
            content_sample = first_chapter.content[:1000]
            
            # Get selection analysis
            analysis = self.design_selector.analyze_content(
                title=self.metadata.title,
                content_sample=content_sample,
                metadata=self.metadata.metadata if hasattr(self.metadata, 'metadata') else None
            )
            
            # Get the template
            template_key = analysis['template']
            self.selected_template = self.design_library.get_template(template_key)
            
            if self.selected_template:
                print(f"🎨 Auto-selected design: {self.selected_template.name}")
                print(f"   Reasoning: {analysis['reasoning']}")
            else:
                print(f"⚠️ Could not select design")
    
    def set_design(self, design_choice: str):
        """Manually set the design template."""
        if not hasattr(self, 'design_library'):
            print("⚠️ Design system not available")
            return False
        
        template = self.design_library.get_template(design_choice)
        if template:
            self.selected_template = template
            self.design_choice = design_choice
            print(f"✅ Design set to: {template.name}")
            return True
        else:
            print(f"❌ Design '{design_choice}' not found")
            print(f"Available designs: {', '.join(self.design_library.list_templates())}")
            return False
    
    def list_available_designs(self):
        """List all available design templates."""
        if not hasattr(self, 'design_library'):
            return []
        
        templates = self.design_library.get_all_templates()
        designs = []
        for template in templates:
            metadata = template.get_metadata()
            designs.append({
                'name': template.name,
                'key': metadata.get('key'),
                'description': template.description,
                'style_type': template.style_type
            })
        return designs

    def analyze_chapter_sections(self, chapter: ChapterContent) -> Dict:
        """
        Analyze chapter sections and assign designs to each.
        Returns design mapping for intelligent section-level styling.
        """
        if not self.section_designs_enabled:
            return None
        
        try:
            from .section_design_intelligence import multi_design_formatter
            
            analysis = multi_design_formatter.process_chapter(
                chapter.content,
                chapter.title
            )
            
            # Cache the design map
            self.chapter_design_maps[chapter.number] = analysis
            
            return analysis
        except ImportError:
            print("⚠️ Section design intelligence not available")
            return None
    
    def enable_section_designs(self, enabled: bool = True):
        """Enable/disable section-level design intelligence."""
        self.section_designs_enabled = enabled
        if enabled:
            print("✅ Section-level design intelligence ENABLED")
        else:
            print("⚠️ Section-level design intelligence DISABLED")
    
    def get_section_design_summary(self, chapter_number: int) -> str:
        """Get human-readable summary of section designs for a chapter."""
        if chapter_number not in self.chapter_design_maps:
            return "No design mapping available"
        
        try:
            from .section_design_intelligence import multi_design_formatter
            
            analysis = self.chapter_design_maps[chapter_number]
            return multi_design_formatter.generate_design_summary(analysis)
        except Exception as e:
            return f"Error generating summary: {e}"

    def add_chapter(self, chapter: ChapterContent):
        """Add a chapter to the book."""
        self.chapters.append(chapter)
        
        # Analyze section designs if enabled
        if self.section_designs_enabled:
            self.analyze_chapter_sections(chapter)
    
    def add_chapter_from_markdown(
        self,
        number: int,
        title: str,
        markdown_content: str,
        epigraph: str = "",
        epigraph_author: str = ""
    ):
        """Add a chapter from markdown content."""
        chapter = ChapterContent(
            number=number,
            title=title,
            content=markdown_content,
            epigraph=epigraph,
            epigraph_author=epigraph_author
        )
        self.chapters.append(chapter)
    
    def _prepare_chapters(self) -> List[Dict]:
        """Prepare chapters for rendering."""
        prepared = []
        
        for chapter in self.chapters:
            # Generate art for chapter header (DALL-E or SVG)
            if self.use_dalle_art and self.art_generator and hasattr(self.art_generator, 'generate_chapter_art'):
                # Use DALL-E
                art_html = self.art_generator.generate_chapter_art(chapter.number, chapter.title)
            else:
                # Use SVG
                art_svg = self.art_generator.generate_geometric_pattern(chapter.number)
                art_html = art_svg
            
            # Convert markdown to HTML
            html_content = self.markdown_converter.convert(
                chapter.content,
                chapter_num=chapter.number
            )
            
            prepared.append({
                'number': chapter.number,
                'title': chapter.title,
                'html_content': html_content,
                'art': art_html,
                'epigraph': chapter.epigraph,
                'epigraph_author': chapter.epigraph_author
            })
        
        return prepared
    
    def _render_css(self) -> str:
        """Render CSS with book title substituted and design template applied."""
        # Start with base CSS
        css = BOOK_CSS.replace('{{ book_title }}', self.metadata.title)
        
        # Apply design template if selected
        if self.selected_template:
            template_css = self.selected_template.get_css()
            # Append template-specific CSS to override base styles
            css += "\n\n/* Design Template: " + self.selected_template.name + " */\n"
            css += template_css
        
        return css
    
    def generate_html(self) -> str:
        """Generate the complete HTML for the book."""
        if not JINJA2_AVAILABLE:
            raise ImportError("Jinja2 is required. Install with: pip install jinja2")
        
        # Prepare data
        prepared_chapters = self._prepare_chapters()
        css = self._render_css()
        
        # Render template
        env = Environment(loader=BaseLoader())
        template = env.from_string(BOOK_HTML_TEMPLATE)
        
        html = template.render(
            metadata=self.metadata,
            chapters=prepared_chapters,
            unit_label=self.unit_label,
            css=css
        )
        
        return html
    
    def generate_pdf(self, filename: str = None) -> str:
        """
        Generate the PDF book.
        
        Args:
            filename: Output filename (default: based on book title)
        
        Returns:
            Path to generated PDF
        """
        if not WEASYPRINT_AVAILABLE:
            raise ImportError(
                "WeasyPrint is required. Install with:\n"
                "  Ubuntu/Debian: sudo apt install python3-weasyprint\n"
                "  Or: pip install weasyprint"
            )
        
        if filename is None:
            safe_title = re.sub(r'[^\w\s-]', '', self.metadata.title).strip()
            safe_title = re.sub(r'\s+', '_', safe_title)
            filename = f"{safe_title}.pdf"
        
        output_path = os.path.join(self.output_dir, filename)
        
        print(f"📚 Generating professional PDF book...")
        print(f"   Title: {self.metadata.title}")
        print(f"   {self.unit_label}s: {len(self.chapters)}")
        
        # Generate HTML
        html_content = self.generate_html()
        
        # Save HTML for debugging
        html_path = output_path.replace('.pdf', '.html')
        with open(html_path, 'w', encoding='utf-8') as f:
            f.write(html_content)
        print(f"   ✅ HTML saved: {html_path}")
        
        # Generate PDF
        print(f"   🔄 Rendering PDF (this may take a moment)...")
        html_doc = HTML(string=html_content, base_url=self.output_dir)
        html_doc.write_pdf(output_path)
        
        print(f"   ✅ PDF saved: {output_path}")
        
        return output_path
    
    def generate_docx_with_styles(self, filename: str = None) -> str:
        """
        Generate a styled DOCX as fallback if WeasyPrint unavailable.
        Uses the existing docx_generator with enhanced styling.
        """
        # Generate markdown first
        combined_md = f"# {self.metadata.title}\n\n"
        combined_md += f"*{self.metadata.author}*\n\n---\n\n"
        
        for chapter in self.chapters:
            combined_md += f"# {self.unit_label} {chapter.number}: {chapter.title}\n\n"
            if chapter.epigraph:
                combined_md += f"> *\"{chapter.epigraph}\"*\n"
                if chapter.epigraph_author:
                    combined_md += f"> — {chapter.epigraph_author}\n"
                combined_md += "\n"
            combined_md += chapter.content + "\n\n"
        
        # Save markdown
        if filename is None:
            safe_title = re.sub(r'[^\w\s-]', '', self.metadata.title).strip()
            safe_title = re.sub(r'\s+', '_', safe_title)
            filename = f"{safe_title}.md"
        
        md_path = os.path.join(self.output_dir, filename)
        with open(md_path, 'w', encoding='utf-8') as f:
            f.write(combined_md)
        
        # Convert to DOCX
        try:
            from src.docx_generator import auto_convert_to_docx
            docx_path = auto_convert_to_docx(md_path, enable_images=True)
            return docx_path
        except Exception as e:
            print(f"⚠️  DOCX generation failed: {e}")
            return md_path


# =============================================================================
# CONVENIENCE FUNCTIONS
# =============================================================================

def create_sample_book() -> IntelligentBookFormatter:
    """Create a sample book for testing."""
    metadata = BookMetadata(
        title="The Political Landscape of South Sudan",
        subtitle="A Comprehensive Analysis of Militarization and Governance",
        author="Research Writing Institute",
        publisher="Academic Press International",
        year=2024,
        dedication="To all those who seek peace and understanding in the world."
    )
    
    formatter = IntelligentBookFormatter(metadata=metadata, art_style='academic')
    
    # Sample chapter 1
    chapter1_content = """
## Introduction

The political landscape of South Sudan presents one of the most complex case studies in modern African governance. Since gaining independence in 2011, the nation has faced tremendous challenges in establishing stable institutions and maintaining peace.

[IMAGE: Map of South Sudan showing its regions and borders]

This chapter provides an overview of the key factors that have shaped South Sudan's political trajectory. We examine the historical context, the major actors involved, and the ongoing challenges that continue to affect the nation's development.

## Historical Background

The history of South Sudan cannot be understood without examining its relationship with Sudan and the long struggle for independence. For decades, the southern regions faced marginalization and conflict.

> The struggle for South Sudan's independence was not merely a political movement, but a profound expression of cultural identity and self-determination.

The signing of the Comprehensive Peace Agreement (CPA) in 2005 marked a turning point, setting the stage for the 2011 referendum that would ultimately lead to independence.

| Event | Year | Significance |
|-------|------|--------------|
| First Civil War | 1955-1972 | Initial conflict |
| Second Civil War | 1983-2005 | Major independence struggle |
| CPA Signed | 2005 | Peace agreement |
| Independence | 2011 | Nation born |

## Current Challenges

The nation continues to face significant governance challenges. Ethnic tensions, resource competition, and institutional weaknesses have contributed to ongoing instability.

[SIDEBAR: Key Statistics]
Population: ~11 million
Area: 619,745 km²
Independence: July 9, 2011
Capital: Juba
[/SIDEBAR]

Understanding these challenges requires a multifaceted approach that considers both internal dynamics and external influences.
"""
    
    formatter.add_chapter_from_markdown(
        number=1,
        title="Introduction to Political Context",
        markdown_content=chapter1_content,
        epigraph="Peace is not merely the absence of war, but the presence of justice.",
        epigraph_author="Martin Luther King Jr."
    )
    
    return formatter


if __name__ == "__main__":
    print("=" * 70)
    print("INTELLIGENT BOOK FORMATTER - Test Run")
    print("=" * 70)
    
    # Check dependencies
    print("\n📦 Checking dependencies...")
    print(f"   Jinja2: {'✅ Available' if JINJA2_AVAILABLE else '❌ Not installed'}")
    print(f"   WeasyPrint: {'✅ Available' if WEASYPRINT_AVAILABLE else '❌ Not installed'}")
    
    # Create sample book
    print("\n📚 Creating sample book...")
    formatter = create_sample_book()
    
    if WEASYPRINT_AVAILABLE and JINJA2_AVAILABLE:
        print("\n🔄 Generating PDF...")
        try:
            pdf_path = formatter.generate_pdf()
            print(f"\n✅ SUCCESS! PDF created: {pdf_path}")
        except Exception as e:
            print(f"\n❌ PDF generation failed: {e}")
            print("   Falling back to DOCX...")
            docx_path = formatter.generate_docx_with_styles()
            print(f"   DOCX created: {docx_path}")
    else:
        print("\n⚠️  WeasyPrint not available. Generating DOCX instead...")
        docx_path = formatter.generate_docx_with_styles()
        print(f"\n✅ DOCX created: {docx_path}")
    
    print("\n" + "=" * 70)
