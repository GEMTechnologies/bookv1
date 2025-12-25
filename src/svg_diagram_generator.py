"""
Professional SVG Diagram Library
=================================

Clean, professional SVG diagrams for textbooks.
No weird AI-generated images - pure clean vector graphics.
"""

from typing import List, Tuple, Optional
from pathlib import Path


class SVGDiagramGenerator:
    """Generate professional SVG diagrams."""
    
    COLORS = {
        'primary': '#1a365d',
        'secondary': '#2c5282',
        'accent': '#3182ce',
        'success': '#38a169',
        'warning': '#d69e2e',
        'danger': '#e53e3e',
        'light': '#e2e8f0',
        'text': '#1a1a1a',
    }
    
    def __init__(self, output_dir: str = "generated_svg"):
        """Initialize SVG generator."""
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
    
    def _svg_header(self, width: int = 800, height: int = 600) -> str:
        """Create SVG header."""
        return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
    <style>
        .title {{ font-size: 20px; font-weight: bold; fill: {self.COLORS['primary']}; }}
        .label {{ font-size: 14px; fill: {self.COLORS['text']}; }}
        .small {{ font-size: 11px; fill: {self.COLORS['text']}; }}
        .box {{ fill: {self.COLORS['accent']}; stroke: {self.COLORS['primary']}; stroke-width: 2; }}
        .line {{ stroke: {self.COLORS['primary']}; stroke-width: 2; fill: none; }}
        .arrow {{ marker-end: url(#arrowhead); }}
    </style>
    <defs>
        <marker id="arrowhead" markerWidth="10" markerHeight="10" refX="9" refY="3" orient="auto">
            <polygon points="0 0, 10 3, 0 6" fill="{self.COLORS['primary']}" />
        </marker>
    </defs>
    <rect width="{width}" height="{height}" fill="white"/>
'''
    
    def _svg_footer(self) -> str:
        """Close SVG."""
        return '</svg>'
    
    def generate_process_framework(self, steps: List[str], filename: str = "process.svg") -> str:
        """Generate a process/methodology framework."""
        svg = self._svg_header(900, 400 + len(steps) * 80)
        svg += f'    <text x="450" y="40" class="title" text-anchor="middle">Process Framework</text>\n'
        
        y = 100
        for i, step in enumerate(steps):
            # Box
            svg += f'    <rect x="100" y="{y}" width="700" height="60" class="box" rx="5"/>\n'
            # Step number
            svg += f'    <circle cx="130" cy="{y + 30}" r="20" fill="{self.COLORS["primary"]}"/>\n'
            svg += f'    <text x="130" y="{y + 35}" class="label" text-anchor="middle" fill="white" font-weight="bold">{i+1}</text>\n'
            # Text
            svg += f'    <text x="170" y="{y + 35}" class="label">{step}</text>\n'
            
            # Arrow to next
            if i < len(steps) - 1:
                svg += f'    <line x1="450" y1="{y + 60}" x2="450" y2="{y + 80}" class="arrow line"/>\n'
            
            y += 80
        
        svg += self._svg_footer()
        output_path = self.output_dir / filename
        with open(output_path, 'w') as f:
            f.write(svg)
        return str(output_path)
    
    def generate_research_framework(self, title: str, components: List[str], 
                                   filename: str = "framework.svg") -> str:
        """Generate a research framework diagram."""
        svg = self._svg_header(900, 600)
        svg += f'    <text x="450" y="40" class="title" text-anchor="middle">{title}</text>\n'
        
        # Central box
        svg += f'    <rect x="300" y="150" width="300" height="80" class="box" rx="5"/>\n'
        svg += f'    <text x="450" y="200" class="label" text-anchor="middle" font-weight="bold" fill="white">Core Framework</text>\n'
        
        # Component boxes around center
        n_components = len(components)
        angles = [i * 360 / n_components for i in range(n_components)]
        
        for i, (angle, component) in enumerate(zip(angles, components)):
            rad = angle * 3.14159 / 180
            cx = 450 + 200 * __import__('math').cos(rad)
            cy = 300 + 150 * __import__('math').sin(rad)
            
            # Component box
            svg += f'    <rect x="{cx - 60}" y="{cy - 30}" width="120" height="60" class="box" rx="5"/>\n'
            svg += f'    <text x="{cx}" y="{cy + 5}" class="small" text-anchor="middle" fill="white" font-weight="bold">{component}</text>\n'
            
            # Connection line
            svg += f'    <line x1="450" y1="190" x2="{cx}" y2="{cy}" class="line" stroke-dasharray="5,5"/>\n'
        
        svg += self._svg_footer()
        output_path = self.output_dir / filename
        with open(output_path, 'w') as f:
            f.write(svg)
        return str(output_path)
    
    def generate_methodology_diagram(self, title: str, phases: List[Tuple[str, str]],
                                    filename: str = "methodology.svg") -> str:
        """Generate a methodology/approach diagram."""
        svg = self._svg_header(1000, 500)
        svg += f'    <text x="500" y="40" class="title" text-anchor="middle">{title}</text>\n'
        
        box_width = 140
        box_height = 60
        spacing = 160
        y = 150
        
        for i, (phase, description) in enumerate(phases):
            x = 80 + i * spacing
            
            # Phase box
            svg += f'    <rect x="{x}" y="{y}" width="{box_width}" height="{box_height}" class="box" rx="3"/>\n'
            svg += f'    <text x="{x + box_width/2}" y="{y + 25}" class="small" text-anchor="middle" fill="white" font-weight="bold">{phase}</text>\n'
            svg += f'    <text x="{x + box_width/2}" y="{y + 45}" class="small" text-anchor="middle" fill="white">{description}</text>\n'
            
            # Arrow to next phase
            if i < len(phases) - 1:
                arrow_x = x + box_width
                svg += f'    <line x1="{arrow_x}" y1="{y + box_height/2}" x2="{arrow_x + 15}" y2="{y + box_height/2}" class="arrow line"/>\n'
        
        svg += self._svg_footer()
        output_path = self.output_dir / filename
        with open(output_path, 'w') as f:
            f.write(svg)
        return str(output_path)
    
    def generate_concept_map(self, central: str, concepts: List[str],
                            filename: str = "concept_map.svg") -> str:
        """Generate a concept map."""
        svg = self._svg_header(800, 800)
        
        # Central concept
        svg += f'    <circle cx="400" cy="400" r="50" fill="{self.COLORS["primary"]}"/>\n'
        svg += f'    <text x="400" y="410" class="label" text-anchor="middle" fill="white" font-weight="bold">{central}</text>\n'
        
        # Surrounding concepts
        import math
        n = len(concepts)
        radius = 250
        
        for i, concept in enumerate(concepts):
            angle = 2 * math.pi * i / n
            x = 400 + radius * math.cos(angle)
            y = 400 + radius * math.sin(angle)
            
            # Connection line
            svg += f'    <line x1="400" y1="400" x2="{x}" y2="{y}" class="line"/>\n'
            
            # Concept circle
            svg += f'    <circle cx="{x}" cy="{y}" r="40" fill="{self.COLORS["accent"]}"/>\n'
            
            # Concept text (wrapped)
            words = concept.split()
            if len(words) > 1:
                svg += f'    <text x="{x}" y="{y - 5}" class="small" text-anchor="middle" fill="white" font-weight="bold">{words[0]}</text>\n'
                svg += f'    <text x="{x}" y="{y + 10}" class="small" text-anchor="middle" fill="white" font-weight="bold">{" ".join(words[1:])}</text>\n'
            else:
                svg += f'    <text x="{x}" y="{y + 5}" class="small" text-anchor="middle" fill="white" font-weight="bold">{concept}</text>\n'
        
        svg += self._svg_footer()
        output_path = self.output_dir / filename
        with open(output_path, 'w') as f:
            f.write(svg)
        return str(output_path)
    
    def generate_comparison_table(self, title: str, items: List[str], 
                                 criteria: List[str], filename: str = "comparison.svg") -> str:
        """Generate a comparison table."""
        svg = self._svg_header(1000, 300 + len(items) * 50)
        svg += f'    <text x="500" y="40" class="title" text-anchor="middle">{title}</text>\n'
        
        cell_width = 200
        cell_height = 40
        start_x = 50
        start_y = 100
        
        # Header row
        svg += f'    <rect x="{start_x}" y="{start_y}" width="{cell_width}" height="{cell_height}" fill="{self.COLORS["primary"]}"/>\n'
        svg += f'    <text x="{start_x + cell_width/2}" y="{start_y + 25}" class="small" text-anchor="middle" fill="white" font-weight="bold">Items</text>\n'
        
        for j, criterion in enumerate(criteria):
            x = start_x + (j + 1) * cell_width
            svg += f'    <rect x="{x}" y="{start_y}" width="{cell_width}" height="{cell_height}" fill="{self.COLORS["primary"]}"/>\n'
            svg += f'    <text x="{x + cell_width/2}" y="{start_y + 25}" class="small" text-anchor="middle" fill="white" font-weight="bold">{criterion}</text>\n'
        
        # Data rows
        for i, item in enumerate(items):
            y = start_y + (i + 1) * cell_height
            
            # Item name
            svg += f'    <rect x="{start_x}" y="{y}" width="{cell_width}" height="{cell_height}" fill="{self.COLORS["light"]}"/>\n'
            svg += f'    <text x="{start_x + cell_width/2}" y="{y + 25}" class="small" text-anchor="middle">{item}</text>\n'
            
            # Criteria cells
            for j in range(len(criteria)):
                x = start_x + (j + 1) * cell_width
                svg += f'    <rect x="{x}" y="{y}" width="{cell_width}" height="{cell_height}" fill="white" stroke="{self.COLORS["primary"]}" stroke-width="1"/>\n'
                svg += f'    <text x="{x + cell_width/2}" y="{y + 25}" class="small" text-anchor="middle">—</text>\n'
        
        svg += self._svg_footer()
        output_path = self.output_dir / filename
        with open(output_path, 'w') as f:
            f.write(svg)
        return str(output_path)


# Convenience functions
def generate_process_framework(steps: List[str]) -> str:
    """Quick process framework generation."""
    generator = SVGDiagramGenerator()
    return generator.generate_process_framework(steps)


def generate_research_framework(title: str, components: List[str]) -> str:
    """Quick research framework generation."""
    generator = SVGDiagramGenerator()
    return generator.generate_research_framework(title, components)


def generate_methodology(title: str, phases: List[Tuple[str, str]]) -> str:
    """Quick methodology generation."""
    generator = SVGDiagramGenerator()
    return generator.generate_methodology_diagram(title, phases)


def generate_concept_map(central: str, concepts: List[str]) -> str:
    """Quick concept map generation."""
    generator = SVGDiagramGenerator()
    return generator.generate_concept_map(central, concepts)
