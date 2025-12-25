"""
Visualization Service - Convert ASCII diagrams and text descriptions to visual graphics.

This module handles:
1. ASCII art → SVG conversion (flowcharts, org charts, frameworks)
2. Framework diagrams generation from descriptions
3. Data visualization (charts, graphs)
4. Conceptual diagrams (process flows, hierarchies)

Optimized for South Sudan academic content.
"""
import os
import re
import json
import hashlib
import math
from typing import Optional, Dict, List, Tuple, Any
from dataclasses import dataclass
from enum import Enum


class DiagramType(Enum):
    """Types of diagrams we can generate."""
    FLOWCHART = "flowchart"
    ORG_CHART = "org_chart"
    FRAMEWORK = "framework"
    HIERARCHY = "hierarchy"
    PROCESS = "process"
    TIMELINE = "timeline"
    COMPARISON = "comparison"
    CYCLE = "cycle"
    PYRAMID = "pyramid"
    VENN = "venn"
    MATRIX = "matrix"
    CONCEPTUAL = "conceptual"


@dataclass
class DiagramElement:
    """An element in a diagram."""
    id: str
    label: str
    type: str = "box"  # box, circle, diamond, arrow
    x: float = 0
    y: float = 0
    width: float = 120
    height: float = 60
    color: str = "#3B82F6"
    connections: List[str] = None


class SouthSudanContext:
    """
    South Sudan-specific data for contextual examples.
    
    Provides authentic names, organizations, locations, and terminology
    for academic content about South Sudan.
    """
    
    # Common South Sudanese names (mix of Dinka, Nuer, and other ethnic groups)
    MALE_NAMES = [
        "Kuol", "Deng", "Majok", "Garang", "Wol", "Mading", "Akol", "Bol",
        "Marial", "Atem", "Mabior", "Lual", "Makuei", "Chol", "Arop", "Lam",
        "Riak", "Gai", "Taban", "Kueth", "Both", "Gatluak", "Puok", "Ruot",
        "Chuol", "Duop", "Lul", "Koang", "Nyuon", "Tut", "Reath", "Gatkuoth",
        "Bior", "Malual", "Thiong", "Monyluak", "Mayen", "Angeth", "Wuor"
    ]
    
    FEMALE_NAMES = [
        "Achol", "Adut", "Akuol", "Ayen", "Nyandeng", "Abuk", "Athieng", "Nyanut",
        "Alek", "Akech", "Nyanwut", "Achiro", "Abuya", "Atong", "Adhieu", "Aluel",
        "Nyakuoth", "Nyamal", "Nyabuay", "Nyakoang", "Nyareath", "Nyaluak",
        "Nyagak", "Nyamuoch", "Nyajuok", "Nyaruach", "Nyaboth", "Nyakume"
    ]
    
    SURNAMES = [
        "Kiir", "Machar", "Wani", "Deng", "Bol", "Atem", "Garang", "Akol",
        "Majok", "Mabior", "Kuol", "Lual", "Makuei", "Malok", "Arop",
        "Taban", "Gai", "Riak", "Gatluak", "Kueth", "Both", "Puok"
    ]
    
    # Government institutions
    GOVERNMENT_BODIES = {
        "executive": [
            "Office of the President",
            "Council of Ministers",
            "Ministry of Defence and Veterans Affairs",
            "Ministry of Interior",
            "Ministry of Foreign Affairs and International Cooperation",
            "Ministry of Finance and Economic Planning",
            "Ministry of Justice and Constitutional Affairs",
            "Ministry of Education and General Instruction",
            "Ministry of Health",
            "Ministry of Agriculture and Food Security",
        ],
        "legislative": [
            "Transitional National Legislative Assembly (TNLA)",
            "Council of States",
        ],
        "judicial": [
            "Supreme Court of South Sudan",
            "Court of Appeal",
            "High Courts",
            "County Courts",
            "Customary Courts",
        ],
        "states": [
            "Central Equatoria State (Juba)",
            "Eastern Equatoria State (Torit)",
            "Western Equatoria State (Yambio)",
            "Jonglei State (Bor)",
            "Upper Nile State (Malakal)",
            "Unity State (Bentiu)",
            "Warrap State (Kuajok)",
            "Northern Bahr el Ghazal State (Aweil)",
            "Western Bahr el Ghazal State (Wau)",
            "Lakes State (Rumbek)",
        ]
    }
    
    # Universities and educational institutions
    UNIVERSITIES = [
        "University of Juba",
        "Upper Nile University (Malakal)",
        "University of Bahr el Ghazal (Wau)",
        "Rumbek University",
        "Dr. John Garang Memorial University of Science and Technology",
        "Catholic University of South Sudan",
        "University of Northern Bahr el Ghazal (Aweil)",
    ]
    
    # Major cities and towns
    CITIES = {
        "Juba": {"population": "500,000+", "state": "Central Equatoria", "role": "National Capital"},
        "Malakal": {"population": "150,000", "state": "Upper Nile", "role": "State Capital"},
        "Wau": {"population": "120,000", "state": "Western Bahr el Ghazal", "role": "State Capital"},
        "Bor": {"population": "80,000", "state": "Jonglei", "role": "State Capital"},
        "Bentiu": {"population": "75,000", "state": "Unity", "role": "State Capital"},
        "Rumbek": {"population": "50,000", "state": "Lakes", "role": "State Capital"},
        "Aweil": {"population": "45,000", "state": "Northern Bahr el Ghazal", "role": "State Capital"},
        "Yambio": {"population": "40,000", "state": "Western Equatoria", "role": "State Capital"},
        "Torit": {"population": "35,000", "state": "Eastern Equatoria", "role": "State Capital"},
        "Kuajok": {"population": "30,000", "state": "Warrap", "role": "State Capital"},
    }
    
    # Ethnic groups
    ETHNIC_GROUPS = {
        "Dinka": {"population_pct": 35, "regions": ["Bahr el Ghazal", "Upper Nile", "Jonglei"]},
        "Nuer": {"population_pct": 15, "regions": ["Upper Nile", "Jonglei", "Unity"]},
        "Shilluk": {"population_pct": 5, "regions": ["Upper Nile"]},
        "Azande": {"population_pct": 4, "regions": ["Western Equatoria"]},
        "Bari": {"population_pct": 3, "regions": ["Central Equatoria"]},
        "Kakwa": {"population_pct": 2, "regions": ["Central Equatoria"]},
        "Kuku": {"population_pct": 2, "regions": ["Central Equatoria"]},
        "Murle": {"population_pct": 2, "regions": ["Jonglei"]},
        "Mandari": {"population_pct": 2, "regions": ["Central Equatoria"]},
        "Didinga": {"population_pct": 1, "regions": ["Eastern Equatoria"]},
        "Lotuho": {"population_pct": 1, "regions": ["Eastern Equatoria"]},
    }
    
    # Peace agreements and political milestones
    PEACE_AGREEMENTS = [
        {"name": "Comprehensive Peace Agreement (CPA)", "year": 2005, "location": "Nairobi, Kenya"},
        {"name": "Agreement on the Resolution of the Conflict in South Sudan (ARCSS)", "year": 2015, "location": "Addis Ababa, Ethiopia"},
        {"name": "Revitalized Agreement (R-ARCSS)", "year": 2018, "location": "Khartoum, Sudan"},
        {"name": "Rome Declaration", "year": 2020, "location": "Rome, Italy"},
    ]
    
    # International organizations active in South Sudan
    INTERNATIONAL_ORGS = [
        "United Nations Mission in South Sudan (UNMISS)",
        "World Food Programme (WFP)",
        "UNICEF South Sudan",
        "International Committee of the Red Cross (ICRC)",
        "Médecins Sans Frontières (MSF)",
        "UNHCR South Sudan",
        "USAID South Sudan",
        "African Union",
        "Intergovernmental Authority on Development (IGAD)",
        "Troika (USA, UK, Norway)",
    ]
    
    @classmethod
    def get_random_name(cls, gender: str = "male", include_surname: bool = True) -> str:
        """Generate a random South Sudanese name."""
        import random
        names = cls.MALE_NAMES if gender.lower() == "male" else cls.FEMALE_NAMES
        first_name = random.choice(names)
        if include_surname:
            surname = random.choice(cls.SURNAMES)
            return f"{first_name} {surname}"
        return first_name
    
    @classmethod
    def get_government_structure(cls) -> Dict:
        """Get government structure for org charts."""
        return cls.GOVERNMENT_BODIES
    
    @classmethod
    def get_states_data(cls) -> List[Dict]:
        """Get data about South Sudan's 10 states."""
        return [
            {"name": name.split(" (")[0], "capital": name.split("(")[1].rstrip(")")}
            for name in cls.GOVERNMENT_BODIES["states"]
        ]


class VisualizationService:
    """
    Generate visual diagrams from text descriptions or ASCII art.
    
    Converts conceptual frameworks, flowcharts, and other diagrams
    into professional SVG graphics suitable for academic books.
    """
    
    # Color schemes for different diagram types
    COLOR_SCHEMES = {
        "academic": {
            "primary": "#1E3A5F",      # Dark blue
            "secondary": "#3B82F6",    # Medium blue
            "accent": "#60A5FA",       # Light blue
            "success": "#10B981",      # Green
            "warning": "#F59E0B",      # Amber
            "error": "#EF4444",        # Red
            "neutral": "#6B7280",      # Gray
            "background": "#F8FAFC",   # Light gray
            "text": "#1F2937",         # Dark gray
        },
        "south_sudan": {
            "primary": "#006847",      # Green (flag)
            "secondary": "#DC143C",    # Red (flag)
            "accent": "#FCD116",       # Gold/Yellow (flag star)
            "success": "#006847",      # Green
            "warning": "#FCD116",      # Gold
            "error": "#DC143C",        # Red
            "neutral": "#4A5568",      # Gray
            "background": "#F8FAFC",   # Light gray
            "text": "#1F2937",         # Dark
            "highlight": "#000000",    # Black (flag)
        },
        "professional": {
            "primary": "#4F46E5",      # Indigo
            "secondary": "#7C3AED",    # Purple
            "accent": "#EC4899",       # Pink
            "success": "#10B981",
            "warning": "#F59E0B",
            "text": "#1F2937",
        }
    }
    
    def __init__(self, output_dir: str = "output/diagrams", scheme: str = "academic"):
        self.output_dir = output_dir
        self.color_scheme = self.COLOR_SCHEMES.get(scheme, self.COLOR_SCHEMES["academic"])
        self.context = SouthSudanContext()
        os.makedirs(output_dir, exist_ok=True)
    
    def _get_cache_path(self, content: str, diagram_type: str) -> str:
        """Generate cache path for diagram."""
        content_hash = hashlib.md5(content.encode()).hexdigest()[:12]
        return os.path.join(self.output_dir, f"{diagram_type}_{content_hash}.svg")
    
    # =========================================================================
    # DIAGRAM TYPE DETECTION
    # =========================================================================
    
    def detect_diagram_type(self, text: str) -> DiagramType:
        """Detect what type of diagram is described or shown in ASCII."""
        text_lower = text.lower()
        
        # Check for explicit diagram type mentions
        type_keywords = {
            DiagramType.FLOWCHART: ['flowchart', 'flow chart', 'process flow', '→', '->'],
            DiagramType.ORG_CHART: ['org chart', 'organization', 'hierarchy', 'reports to', 'structure'],
            DiagramType.FRAMEWORK: ['framework', 'model', 'conceptual', 'theoretical'],
            DiagramType.HIERARCHY: ['hierarchy', 'levels', 'top-down', 'bottom-up'],
            DiagramType.PROCESS: ['process', 'steps', 'stage', 'phase', 'procedure'],
            DiagramType.TIMELINE: ['timeline', 'chronolog', 'history', 'dates', 'year'],
            DiagramType.COMPARISON: ['comparison', 'versus', 'vs', 'compare', 'contrast'],
            DiagramType.CYCLE: ['cycle', 'circular', 'loop', 'recurring', 'continuous'],
            DiagramType.PYRAMID: ['pyramid', 'hierarchy', 'levels', 'tier'],
            DiagramType.VENN: ['venn', 'overlap', 'intersection', 'common'],
            DiagramType.MATRIX: ['matrix', '2x2', 'quadrant', 'grid'],
        }
        
        for diagram_type, keywords in type_keywords.items():
            for keyword in keywords:
                if keyword in text_lower:
                    return diagram_type
        
        # Check for ASCII patterns
        if '┌' in text or '│' in text or '├' in text or '+--' in text:
            if 'step' in text_lower or 'process' in text_lower:
                return DiagramType.FLOWCHART
            return DiagramType.HIERARCHY
        
        if '→' in text or '->' in text:
            return DiagramType.FLOWCHART
        
        return DiagramType.CONCEPTUAL
    
    # =========================================================================
    # SVG GENERATION UTILITIES
    # =========================================================================
    
    def _svg_header(self, width: int, height: int) -> str:
        """Generate SVG header with embedded styles."""
        return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">
  <defs>
    <style>
      .title {{ font-family: Georgia, serif; font-size: 18px; font-weight: bold; fill: {self.color_scheme["text"]}; }}
      .label {{ font-family: Arial, sans-serif; font-size: 12px; fill: {self.color_scheme["text"]}; }}
      .small {{ font-family: Arial, sans-serif; font-size: 10px; fill: {self.color_scheme["neutral"]}; }}
      .box {{ stroke: {self.color_scheme["primary"]}; stroke-width: 2; fill: white; }}
      .box-filled {{ stroke: {self.color_scheme["primary"]}; stroke-width: 2; fill: {self.color_scheme["background"]}; }}
      .arrow {{ stroke: {self.color_scheme["secondary"]}; stroke-width: 2; fill: none; marker-end: url(#arrowhead); }}
      .connector {{ stroke: {self.color_scheme["neutral"]}; stroke-width: 1.5; fill: none; }}
    </style>
    <marker id="arrowhead" markerWidth="10" markerHeight="7" refX="9" refY="3.5" orient="auto">
      <polygon points="0 0, 10 3.5, 0 7" fill="{self.color_scheme["secondary"]}" />
    </marker>
    <filter id="shadow" x="-20%" y="-20%" width="140%" height="140%">
      <feDropShadow dx="2" dy="2" stdDeviation="2" flood-opacity="0.15"/>
    </filter>
  </defs>
'''
    
    def _svg_box(
        self, 
        x: float, y: float, 
        width: float, height: float, 
        label: str, 
        color: str = None,
        rounded: bool = True,
        shadow: bool = True
    ) -> str:
        """Generate an SVG box with label."""
        color = color or self.color_scheme["primary"]
        rx = "8" if rounded else "0"
        filter_attr = 'filter="url(#shadow)"' if shadow else ''
        
        # Wrap text if too long
        lines = self._wrap_text(label, int(width / 8))
        line_height = 14
        text_y = y + (height / 2) - (len(lines) * line_height / 2) + 12
        
        text_elements = '\n'.join([
            f'    <text x="{x + width/2}" y="{text_y + i * line_height}" text-anchor="middle" class="label">{line}</text>'
            for i, line in enumerate(lines)
        ])
        
        return f'''  <rect x="{x}" y="{y}" width="{width}" height="{height}" rx="{rx}" 
        style="fill: white; stroke: {color}; stroke-width: 2;" {filter_attr}/>
{text_elements}
'''
    
    def _svg_circle(
        self, 
        cx: float, cy: float, 
        r: float, 
        label: str, 
        color: str = None
    ) -> str:
        """Generate an SVG circle with label."""
        color = color or self.color_scheme["primary"]
        return f'''  <circle cx="{cx}" cy="{cy}" r="{r}" 
        style="fill: white; stroke: {color}; stroke-width: 2;" filter="url(#shadow)"/>
  <text x="{cx}" y="{cy + 4}" text-anchor="middle" class="label">{label}</text>
'''
    
    def _svg_arrow(self, x1: float, y1: float, x2: float, y2: float, label: str = "") -> str:
        """Generate an SVG arrow line."""
        mid_x = (x1 + x2) / 2
        mid_y = (y1 + y2) / 2 - 8
        
        arrow = f'  <line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" class="arrow"/>\n'
        if label:
            arrow += f'  <text x="{mid_x}" y="{mid_y}" text-anchor="middle" class="small">{label}</text>\n'
        return arrow
    
    def _wrap_text(self, text: str, max_chars: int = 15) -> List[str]:
        """Wrap text into multiple lines."""
        words = text.split()
        lines = []
        current_line = []
        current_length = 0
        
        for word in words:
            if current_length + len(word) + 1 <= max_chars:
                current_line.append(word)
                current_length += len(word) + 1
            else:
                if current_line:
                    lines.append(' '.join(current_line))
                current_line = [word]
                current_length = len(word)
        
        if current_line:
            lines.append(' '.join(current_line))
        
        return lines[:4]  # Max 4 lines
    
    # =========================================================================
    # SPECIFIC DIAGRAM GENERATORS
    # =========================================================================
    
    def generate_flowchart(self, steps: List[str], title: str = "") -> str:
        """Generate a vertical flowchart SVG."""
        box_width = 200
        box_height = 50
        spacing_y = 30
        padding = 40
        
        height = padding * 2 + len(steps) * (box_height + spacing_y) + 40
        width = box_width + padding * 2
        
        svg = self._svg_header(width, height)
        
        # Title
        if title:
            svg += f'  <text x="{width/2}" y="25" text-anchor="middle" class="title">{title}</text>\n'
            start_y = 50
        else:
            start_y = padding
        
        # Boxes and arrows
        for i, step in enumerate(steps):
            y = start_y + i * (box_height + spacing_y)
            x = padding
            
            svg += self._svg_box(x, y, box_width, box_height, step)
            
            # Arrow to next box
            if i < len(steps) - 1:
                arrow_y1 = y + box_height
                arrow_y2 = y + box_height + spacing_y
                svg += self._svg_arrow(x + box_width/2, arrow_y1, x + box_width/2, arrow_y2)
        
        svg += '</svg>'
        return svg
    
    def generate_org_chart(self, structure: Dict[str, Any], title: str = "") -> str:
        """Generate an organizational chart SVG."""
        box_width = 150
        box_height = 45
        h_spacing = 20
        v_spacing = 50
        
        # Calculate dimensions based on structure
        def count_leaves(node):
            if isinstance(node, str):
                return 1
            if isinstance(node, list):
                return len(node)
            return sum(count_leaves(v) for v in node.values())
        
        max_width = count_leaves(structure) * (box_width + h_spacing)
        levels = 3  # Assuming 3 levels
        height = levels * (box_height + v_spacing) + 100
        width = max(max_width, 600)
        
        svg = self._svg_header(width, height)
        
        if title:
            svg += f'  <text x="{width/2}" y="30" text-anchor="middle" class="title">{title}</text>\n'
        
        # Draw structure recursively
        def draw_node(label, x, y, children=None):
            nonlocal svg
            svg += self._svg_box(x - box_width/2, y, box_width, box_height, label, 
                               color=self.color_scheme["primary"])
            
            if children:
                child_width = (box_width + h_spacing) * len(children)
                start_x = x - child_width/2 + box_width/2
                child_y = y + box_height + v_spacing
                
                for i, child in enumerate(children):
                    child_x = start_x + i * (box_width + h_spacing)
                    # Connector line
                    svg += f'  <line x1="{x}" y1="{y + box_height}" x2="{child_x}" y2="{child_y}" class="connector"/>\n'
                    
                    if isinstance(child, dict):
                        for child_label, grandchildren in child.items():
                            draw_node(child_label, child_x, child_y, 
                                     grandchildren if isinstance(grandchildren, list) else [grandchildren])
                    else:
                        draw_node(child, child_x, child_y)
        
        # Start from top
        if isinstance(structure, dict):
            for root_label, children in structure.items():
                draw_node(root_label, width/2, 60, 
                         children if isinstance(children, list) else [children])
                break
        
        svg += '</svg>'
        return svg
    
    def generate_framework(self, components: List[Dict], title: str = "", layout: str = "grid") -> str:
        """Generate a conceptual framework diagram."""
        padding = 40
        box_width = 180
        box_height = 80
        spacing = 30
        
        if layout == "grid":
            # Arrange in 2x2 or 3x2 grid
            cols = 2 if len(components) <= 4 else 3
            rows = math.ceil(len(components) / cols)
            
            width = padding * 2 + cols * box_width + (cols - 1) * spacing
            height = padding * 2 + rows * box_height + (rows - 1) * spacing + 60
            
            svg = self._svg_header(width, height)
            
            if title:
                svg += f'  <text x="{width/2}" y="30" text-anchor="middle" class="title">{title}</text>\n'
            
            colors = [self.color_scheme["primary"], self.color_scheme["secondary"],
                     self.color_scheme["success"], self.color_scheme["warning"]]
            
            for i, component in enumerate(components):
                row = i // cols
                col = i % cols
                
                x = padding + col * (box_width + spacing)
                y = 50 + row * (box_height + spacing)
                
                label = component.get("name", component) if isinstance(component, dict) else component
                color = colors[i % len(colors)]
                
                svg += self._svg_box(x, y, box_width, box_height, label, color=color)
        
        else:  # circular layout
            center_x = 300
            center_y = 250
            radius = 150
            
            width = 600
            height = 500
            
            svg = self._svg_header(width, height)
            
            if title:
                svg += f'  <text x="{center_x}" y="30" text-anchor="middle" class="title">{title}</text>\n'
            
            # Central concept
            svg += self._svg_circle(center_x, center_y, 50, "Core", self.color_scheme["primary"])
            
            # Surrounding elements
            n = len(components)
            for i, component in enumerate(components):
                angle = (2 * math.pi * i / n) - math.pi/2
                x = center_x + radius * math.cos(angle)
                y = center_y + radius * math.sin(angle)
                
                label = component.get("name", component) if isinstance(component, dict) else component
                svg += self._svg_box(x - box_width/3, y - 25, box_width*2/3, 50, label)
                
                # Connector to center
                svg += f'  <line x1="{center_x}" y1="{center_y}" x2="{x}" y2="{y}" class="connector"/>\n'
        
        svg += '</svg>'
        return svg
    
    def generate_timeline(self, events: List[Dict], title: str = "") -> str:
        """Generate a timeline diagram."""
        padding = 50
        event_spacing = 120
        
        width = padding * 2 + len(events) * event_spacing
        height = 300
        
        svg = self._svg_header(width, height)
        
        if title:
            svg += f'  <text x="{width/2}" y="30" text-anchor="middle" class="title">{title}</text>\n'
        
        # Main timeline line
        line_y = 150
        svg += f'  <line x1="{padding}" y1="{line_y}" x2="{width - padding}" y2="{line_y}" '
        svg += f'style="stroke: {self.color_scheme["primary"]}; stroke-width: 3;"/>\n'
        
        # Events
        for i, event in enumerate(events):
            x = padding + 30 + i * event_spacing
            
            # Marker
            svg += f'  <circle cx="{x}" cy="{line_y}" r="8" fill="{self.color_scheme["secondary"]}"/>\n'
            
            # Year/date
            year = event.get("year", event.get("date", ""))
            svg += f'  <text x="{x}" y="{line_y + 25}" text-anchor="middle" class="label" '
            svg += f'font-weight="bold">{year}</text>\n'
            
            # Event description (alternating above/below)
            desc = event.get("name", event.get("description", str(event)))
            desc_y = line_y - 30 if i % 2 == 0 else line_y + 50
            
            lines = self._wrap_text(desc, 15)
            for j, line in enumerate(lines):
                svg += f'  <text x="{x}" y="{desc_y + j * 14}" text-anchor="middle" class="small">{line}</text>\n'
        
        svg += '</svg>'
        return svg
    
    def generate_hierarchy_pyramid(self, levels: List[str], title: str = "") -> str:
        """Generate a pyramid hierarchy diagram."""
        width = 500
        height = 400
        
        svg = self._svg_header(width, height)
        
        if title:
            svg += f'  <text x="{width/2}" y="30" text-anchor="middle" class="title">{title}</text>\n'
        
        n_levels = len(levels)
        pyramid_height = 300
        pyramid_top_y = 60
        
        colors = [
            self.color_scheme["primary"],
            self.color_scheme["secondary"],
            self.color_scheme["success"],
            self.color_scheme["warning"],
            self.color_scheme["neutral"],
        ]
        
        for i, level in enumerate(levels):
            # Calculate trapezoid dimensions
            level_height = pyramid_height / n_levels
            y = pyramid_top_y + i * level_height
            
            # Width increases as we go down
            top_width = 100 + (i * 60)
            bottom_width = 100 + ((i + 1) * 60)
            
            x_top_left = (width - top_width) / 2
            x_top_right = x_top_left + top_width
            x_bottom_left = (width - bottom_width) / 2
            x_bottom_right = x_bottom_left + bottom_width
            
            color = colors[i % len(colors)]
            
            # Draw trapezoid
            points = f"{x_top_left},{y} {x_top_right},{y} {x_bottom_right},{y + level_height} {x_bottom_left},{y + level_height}"
            svg += f'  <polygon points="{points}" style="fill: {color}; stroke: white; stroke-width: 2;" opacity="0.8"/>\n'
            
            # Label
            svg += f'  <text x="{width/2}" y="{y + level_height/2 + 5}" text-anchor="middle" '
            svg += f'style="fill: white; font-weight: bold;" class="label">{level}</text>\n'
        
        svg += '</svg>'
        return svg
    
    # =========================================================================
    # VENN DIAGRAM
    # =========================================================================
    
    def generate_venn(self, sets: List[Dict], title: str = "") -> str:
        """
        Generate a Venn diagram with 2-3 overlapping circles.
        
        Args:
            sets: List of dicts with 'name' and optionally 'items'
        """
        width = 500
        height = 400
        
        svg = self._svg_header(width, height)
        
        if title:
            svg += f'  <text x="{width/2}" y="30" text-anchor="middle" class="title">{title}</text>\n'
        
        colors = [
            self.color_scheme["primary"],
            self.color_scheme["secondary"],
            self.color_scheme["success"],
        ]
        
        n = min(len(sets), 3)
        center_y = 220
        radius = 100
        
        if n == 2:
            # Two overlapping circles
            positions = [(180, center_y), (320, center_y)]
        else:
            # Three circles in triangle
            positions = [
                (250, 150),
                (170, 280),
                (330, 280),
            ]
        
        # Draw circles with transparency
        for i, (cx, cy) in enumerate(positions[:n]):
            color = colors[i]
            label = sets[i].get('name', sets[i]) if isinstance(sets[i], dict) else sets[i]
            
            svg += f'  <circle cx="{cx}" cy="{cy}" r="{radius}" '
            svg += f'style="fill: {color}; opacity: 0.4; stroke: {color}; stroke-width: 2;"/>\n'
            
            # Label outside circle
            label_y = cy - radius - 15 if i == 0 else cy + radius + 20
            svg += f'  <text x="{cx}" y="{label_y}" text-anchor="middle" class="label" font-weight="bold">{label}</text>\n'
        
        # Intersection label
        if n >= 2:
            svg += f'  <text x="{width/2}" y="{center_y + 5}" text-anchor="middle" class="small">Overlap</text>\n'
        
        svg += '</svg>'
        return svg
    
    def generate_venn_2(self, set_a: str, set_b: str, title: str = "") -> str:
        """Convenience method for 2-set Venn diagram."""
        return self.generate_venn([set_a, set_b], title)
    
    def generate_venn_3(self, set_a: str, set_b: str, set_c: str, title: str = "") -> str:
        """Convenience method for 3-set Venn diagram."""
        return self.generate_venn([set_a, set_b, set_c], title)
    
    # =========================================================================
    # MATRIX / QUADRANT DIAGRAM
    # =========================================================================
    
    def generate_matrix(self, quadrants: List[str], title: str = "", 
                        x_axis: str = "", y_axis: str = "",
                        x_labels: tuple = None, y_labels: tuple = None) -> str:
        """
        Generate a 2x2 matrix/quadrant diagram.
        
        Args:
            quadrants: List of 4 labels [top-left, top-right, bottom-left, bottom-right]
            x_axis, y_axis: Axis labels
        """
        width = 500
        height = 450
        
        svg = self._svg_header(width, height)
        
        if title:
            svg += f'  <text x="{width/2}" y="30" text-anchor="middle" class="title">{title}</text>\n'
        
        # Grid dimensions
        grid_x = 100
        grid_y = 70
        cell_w = 175
        cell_h = 150
        
        colors = [
            self.color_scheme["success"],
            self.color_scheme["primary"],
            self.color_scheme["warning"],
            self.color_scheme["secondary"],
        ]
        
        # Draw 4 quadrants
        positions = [
            (grid_x, grid_y),                    # Top-left
            (grid_x + cell_w, grid_y),           # Top-right
            (grid_x, grid_y + cell_h),           # Bottom-left
            (grid_x + cell_w, grid_y + cell_h),  # Bottom-right
        ]
        
        for i, (x, y) in enumerate(positions):
            if i < len(quadrants):
                label = quadrants[i]
                color = colors[i]
                
                svg += f'  <rect x="{x}" y="{y}" width="{cell_w}" height="{cell_h}" '
                svg += f'style="fill: {color}; opacity: 0.2; stroke: {color}; stroke-width: 2;"/>\n'
                
                # Wrap and center label
                lines = self._wrap_text(label, 18)
                text_y = y + cell_h/2 - (len(lines) * 7) + 10
                for j, line in enumerate(lines):
                    svg += f'  <text x="{x + cell_w/2}" y="{text_y + j*16}" text-anchor="middle" class="label">{line}</text>\n'
        
        # Axis labels - support both x_axis/y_axis and x_labels/y_labels
        x_label = x_axis or (x_labels[1] if x_labels and len(x_labels) > 1 else "")
        y_label = y_axis or (y_labels[1] if y_labels and len(y_labels) > 1 else "")
        
        if x_label:
            svg += f'  <text x="{grid_x + cell_w}" y="{grid_y + cell_h*2 + 30}" text-anchor="middle" class="label">{x_label} →</text>\n'
        if y_label:
            svg += f'  <text x="{grid_x - 30}" y="{grid_y + cell_h}" text-anchor="middle" class="label" '
            svg += f'transform="rotate(-90, {grid_x - 30}, {grid_y + cell_h})">↑ {y_label}</text>\n'
        
        svg += '</svg>'
        return svg
    
    # =========================================================================
    # CYCLE DIAGRAM
    # =========================================================================
    
    def generate_cycle(self, steps: List[str], title: str = "") -> str:
        """Generate a circular cycle diagram with arrows."""
        width = 500
        height = 450
        
        svg = self._svg_header(width, height)
        
        if title:
            svg += f'  <text x="{width/2}" y="30" text-anchor="middle" class="title">{title}</text>\n'
        
        center_x = 250
        center_y = 250
        radius = 140
        
        n = len(steps)
        colors = [
            self.color_scheme["primary"],
            self.color_scheme["secondary"],
            self.color_scheme["success"],
            self.color_scheme["warning"],
            self.color_scheme["accent"],
        ]
        
        # Draw cycle arrows (background)
        svg += f'  <circle cx="{center_x}" cy="{center_y}" r="{radius - 30}" '
        svg += f'style="fill: none; stroke: {self.color_scheme["neutral"]}; stroke-width: 3; stroke-dasharray: 10 5;"/>\n'
        
        # Draw nodes
        for i, step in enumerate(steps):
            angle = (2 * math.pi * i / n) - math.pi/2
            x = center_x + radius * math.cos(angle)
            y = center_y + radius * math.sin(angle)
            
            color = colors[i % len(colors)]
            
            # Node circle
            svg += f'  <circle cx="{x}" cy="{y}" r="40" '
            svg += f'style="fill: {color}; stroke: white; stroke-width: 3;" filter="url(#shadow)"/>\n'
            
            # Number
            svg += f'  <text x="{x}" y="{y - 8}" text-anchor="middle" style="fill: white; font-size: 18px; font-weight: bold;">{i+1}</text>\n'
            
            # Step label below number
            lines = self._wrap_text(step, 10)
            for j, line in enumerate(lines[:2]):
                svg += f'  <text x="{x}" y="{y + 10 + j*12}" text-anchor="middle" style="fill: white; font-size: 9px;">{line}</text>\n'
            
            # Arrow to next node
            next_i = (i + 1) % n
            next_angle = (2 * math.pi * next_i / n) - math.pi/2
            
            # Arrow midpoint on arc
            mid_angle = (angle + next_angle) / 2
            if next_angle < angle:
                mid_angle += math.pi
            
            arrow_x = center_x + (radius - 30) * math.cos(mid_angle)
            arrow_y = center_y + (radius - 30) * math.sin(mid_angle)
            
            # Arrowhead direction
            arrow_dir = mid_angle + math.pi/2
            svg += f'  <polygon points="{arrow_x},{arrow_y} '
            svg += f'{arrow_x - 8*math.cos(arrow_dir) - 5*math.sin(arrow_dir)},{arrow_y - 8*math.sin(arrow_dir) + 5*math.cos(arrow_dir)} '
            svg += f'{arrow_x - 8*math.cos(arrow_dir) + 5*math.sin(arrow_dir)},{arrow_y - 8*math.sin(arrow_dir) - 5*math.cos(arrow_dir)}" '
            svg += f'fill="{self.color_scheme["neutral"]}"/>\n'
        
        svg += '</svg>'
        return svg
    
    # =========================================================================
    # PROCESS DIAGRAM (Horizontal)
    # =========================================================================
    
    def generate_process(self, steps: List[str], title: str = "") -> str:
        """
        Generate a horizontal process flow diagram with arrows.
        
        Args:
            steps: List of step labels
            title: Optional title
        """
        n = len(steps)
        step_width = 100
        arrow_width = 40
        width = max(550, n * (step_width + arrow_width) + 50)
        height = 200
        
        svg = self._svg_header(width, height)
        
        if title:
            svg += f'  <text x="{width/2}" y="30" text-anchor="middle" class="title">{title}</text>\n'
        
        colors = [
            self.color_scheme["primary"],
            self.color_scheme["secondary"],
            self.color_scheme["success"],
            self.color_scheme["warning"],
            self.color_scheme["accent"],
        ]
        
        start_x = 30
        y = 100
        
        for i, step in enumerate(steps):
            x = start_x + i * (step_width + arrow_width)
            color = colors[i % len(colors)]
            
            # Step box
            svg += f'  <rect x="{x}" y="{y - 40}" width="{step_width}" height="80" rx="8" '
            svg += f'style="fill: {color};" filter="url(#shadow)"/>\n'
            
            # Step number
            svg += f'  <text x="{x + step_width/2}" y="{y - 10}" text-anchor="middle" '
            svg += f'style="fill: white; font-size: 18px; font-weight: bold;">{i + 1}</text>\n'
            
            # Step label
            lines = self._wrap_text(step, 12)
            for j, line in enumerate(lines[:2]):
                svg += f'  <text x="{x + step_width/2}" y="{y + 10 + j*14}" text-anchor="middle" '
                svg += f'style="fill: white; font-size: 10px;">{line}</text>\n'
            
            # Arrow to next step
            if i < n - 1:
                arrow_x = x + step_width + 5
                svg += f'  <line x1="{arrow_x}" y1="{y}" x2="{arrow_x + arrow_width - 15}" y2="{y}" '
                svg += f'style="stroke: {self.color_scheme["neutral"]}; stroke-width: 3;"/>\n'
                svg += f'  <polygon points="{arrow_x + arrow_width - 5},{y} '
                svg += f'{arrow_x + arrow_width - 15},{y - 8} {arrow_x + arrow_width - 15},{y + 8}" '
                svg += f'fill="{self.color_scheme["neutral"]}"/>\n'
        
        svg += '</svg>'
        return svg
    
    # =========================================================================
    # COMPARISON DIAGRAM
    # =========================================================================
    
    def generate_comparison(self, left: Dict, right: Dict, title: str = "") -> str:
        """
        Generate a side-by-side comparison diagram.
        
        Args:
            left: Dict with 'title' and 'items' list
            right: Dict with 'title' and 'items' list
        """
        width = 550
        
        left_items = left.get('items', [left.get('title', 'Left')])
        right_items = right.get('items', [right.get('title', 'Right')])
        max_items = max(len(left_items), len(right_items))
        
        height = 120 + max_items * 35
        
        svg = self._svg_header(width, height)
        
        if title:
            svg += f'  <text x="{width/2}" y="30" text-anchor="middle" class="title">{title}</text>\n'
        
        # Left column header
        left_title = left.get('title', 'Option A')
        svg += f'  <rect x="30" y="50" width="220" height="40" rx="5" '
        svg += f'style="fill: {self.color_scheme["primary"]};"/>\n'
        svg += f'  <text x="140" y="75" text-anchor="middle" style="fill: white; font-weight: bold;" class="label">{left_title}</text>\n'
        
        # Right column header
        right_title = right.get('title', 'Option B')
        svg += f'  <rect x="300" y="50" width="220" height="40" rx="5" '
        svg += f'style="fill: {self.color_scheme["secondary"]};"/>\n'
        svg += f'  <text x="410" y="75" text-anchor="middle" style="fill: white; font-weight: bold;" class="label">{right_title}</text>\n'
        
        # VS circle
        svg += f'  <circle cx="{width/2}" cy="70" r="20" style="fill: {self.color_scheme["warning"]};"/>\n'
        svg += f'  <text x="{width/2}" y="75" text-anchor="middle" style="fill: white; font-weight: bold; font-size: 11px;">VS</text>\n'
        
        # Items
        for i in range(max_items):
            y = 105 + i * 35
            
            # Left item
            if i < len(left_items):
                svg += f'  <rect x="30" y="{y}" width="220" height="30" rx="3" '
                svg += f'style="fill: {self.color_scheme["background"]}; stroke: {self.color_scheme["primary"]}; stroke-width: 1;"/>\n'
                svg += f'  <text x="140" y="{y + 20}" text-anchor="middle" class="small">{left_items[i]}</text>\n'
            
            # Right item
            if i < len(right_items):
                svg += f'  <rect x="300" y="{y}" width="220" height="30" rx="3" '
                svg += f'style="fill: {self.color_scheme["background"]}; stroke: {self.color_scheme["secondary"]}; stroke-width: 1;"/>\n'
                svg += f'  <text x="410" y="{y + 20}" text-anchor="middle" class="small">{right_items[i]}</text>\n'
        
        svg += '</svg>'
        return svg
    
    # =========================================================================
    # SOUTH SUDAN SPECIFIC DIAGRAMS
    # =========================================================================
    
    def generate_south_sudan_government_structure(self) -> str:
        """Generate South Sudan government structure diagram."""
        structure = {
            "President of South Sudan": [
                {
                    "First Vice President": [
                        "Deputy Ministers"
                    ]
                },
                {
                    "Vice Presidents (5)": [
                        "Cluster Ministries"
                    ]
                },
                {
                    "Council of Ministers": [
                        "35 Ministries"
                    ]
                },
            ]
        }
        return self.generate_org_chart(structure, "Government of South Sudan Structure")
    
    def generate_south_sudan_peace_timeline(self) -> str:
        """Generate timeline of peace agreements."""
        return self.generate_timeline(
            self.context.PEACE_AGREEMENTS,
            "South Sudan Peace Process Timeline"
        )
    
    def generate_south_sudan_states_map_legend(self) -> str:
        """Generate a legend/key for South Sudan's 10 states."""
        states = self.context.get_states_data()
        
        width = 400
        height = len(states) * 35 + 80
        
        svg = self._svg_header(width, height)
        svg += f'  <text x="{width/2}" y="30" text-anchor="middle" class="title">States of South Sudan</text>\n'
        
        colors = ["#006847", "#DC143C", "#FCD116", "#0047AB", "#8B4513",
                  "#4B0082", "#FF6347", "#2E8B57", "#DAA520", "#708090"]
        
        for i, state in enumerate(states):
            y = 55 + i * 35
            color = colors[i % len(colors)]
            
            # Color box
            svg += f'  <rect x="20" y="{y}" width="25" height="25" fill="{color}" rx="3"/>\n'
            
            # State name
            svg += f'  <text x="55" y="{y + 17}" class="label">{state["name"]}</text>\n'
            
            # Capital
            svg += f'  <text x="250" y="{y + 17}" class="small">Capital: {state["capital"]}</text>\n'
        
        svg += '</svg>'
        return svg
    
    # =========================================================================
    # ASCII TO SVG CONVERSION
    # =========================================================================
    
    def convert_ascii_to_svg(self, ascii_art: str, title: str = "") -> str:
        """
        Convert ASCII art diagram to SVG.
        
        Supports patterns like:
        ┌─────────┐
        │  Label  │
        └────┬────┘
             │
             ▼
        ┌─────────┐
        │  Next   │
        └─────────┘
        
        Or simpler:
        +--------+
        | Label  |
        +---+----+
            |
            v
        +--------+
        | Next   |
        +--------+
        """
        # Parse ASCII to find boxes and connections
        lines = ascii_art.strip().split('\n')
        
        # Find boxes (text between | or │)
        boxes = []
        current_box = None
        
        for i, line in enumerate(lines):
            # Check for box content
            if '│' in line or '|' in line:
                content = re.sub(r'[│|]', '', line).strip()
                if content:
                    boxes.append({"label": content, "line": i})
        
        if not boxes:
            # Try to extract from other patterns
            for i, line in enumerate(lines):
                stripped = line.strip()
                if stripped and not any(c in stripped for c in '┌┐└┘─│├┤┬┴┼+|-'):
                    if not stripped.startswith(('│', '|', '↓', '→', 'v', '>')):
                        boxes.append({"label": stripped, "line": i})
        
        # Generate flowchart from boxes
        if boxes:
            return self.generate_flowchart([b["label"] for b in boxes], title)
        
        return self.generate_framework(["Could not parse ASCII"], "Parse Error")
    
    # =========================================================================
    # MAIN ENTRY POINTS
    # =========================================================================
    
    def create_diagram(
        self,
        description: str,
        diagram_type: DiagramType = None,
        title: str = "",
        save: bool = True
    ) -> str:
        """
        Create a diagram from a text description.
        
        Args:
            description: Text describing the diagram or ASCII art
            diagram_type: Override auto-detection
            title: Title for the diagram
            save: Whether to save to file
        
        Returns:
            Path to saved SVG file or SVG content
        """
        # Detect type if not specified
        if diagram_type is None:
            diagram_type = self.detect_diagram_type(description)
        
        print(f"      📊 Creating {diagram_type.value} diagram...")
        
        # Check if it's ASCII art
        if any(c in description for c in '┌│└├┬┴┼+|'):
            svg = self.convert_ascii_to_svg(description, title)
        
        # Parse description for structured data
        elif diagram_type == DiagramType.FLOWCHART:
            # Extract steps from numbered list or arrows
            steps = re.findall(r'(?:\d+\.\s*|→\s*|>\s*)([^→\n]+)', description)
            if not steps:
                steps = [s.strip() for s in description.split('\n') if s.strip()]
            svg = self.generate_flowchart(steps[:10], title)
        
        elif diagram_type == DiagramType.TIMELINE:
            # Extract year: event patterns
            events = []
            for match in re.finditer(r'(\d{4})[:\-\s]+([^,\n]+)', description):
                events.append({"year": match.group(1), "name": match.group(2).strip()})
            if events:
                svg = self.generate_timeline(events, title)
            else:
                svg = self.generate_timeline(self.context.PEACE_AGREEMENTS, title or "Timeline")
        
        elif diagram_type == DiagramType.HIERARCHY or diagram_type == DiagramType.PYRAMID:
            # Extract levels
            levels = [s.strip() for s in description.split('\n') if s.strip()]
            if len(levels) < 2:
                levels = ["Top Level", "Middle Level", "Base Level"]
            svg = self.generate_hierarchy_pyramid(levels[:6], title)
        
        elif diagram_type == DiagramType.FRAMEWORK:
            # Extract components
            components = re.findall(r'(?:\d+\.\s*|\*\s*|\-\s*)([^\n]+)', description)
            if not components:
                components = [s.strip() for s in description.split(',')]
            svg = self.generate_framework(
                [{"name": c} for c in components[:8]],
                title,
                layout="circular" if len(components) > 4 else "grid"
            )
        
        elif diagram_type == DiagramType.ORG_CHART:
            # Use South Sudan government structure as example
            svg = self.generate_south_sudan_government_structure()
        
        elif diagram_type == DiagramType.VENN:
            # Extract sets for Venn diagram
            # Try to find text between quotes or separated by common delimiters
            potential_sets = re.findall(r'"([^"]+)"', description)
            if not potential_sets:
                potential_sets = re.split(r'\s*(?:AND|&|\+|,|vs\.?|overlap|intersect|intersection)\s*', description, flags=re.IGNORECASE)
            
            parts = [p.strip() for p in potential_sets if p.strip()]
            
            if len(parts) >= 3:
                svg = self.generate_venn_3(parts[0], parts[1], parts[2], title)
            elif len(parts) >= 2:
                svg = self.generate_venn_2(parts[0], parts[1], title)
            else:
                # If we only found one part or couldn't parse well, use the part we found vs a default
                set_a = parts[0] if parts else "Component A"
                svg = self.generate_venn_2(set_a, "Intersection Zone", title or description)

        
        elif diagram_type == DiagramType.MATRIX:
            # Extract quadrants (expects format: Q1, Q2, Q3, Q4 or similar)
            quadrants = re.findall(r'(?:\d\.\s*|Q\d:\s*|\*\s*)([^\n,]+)', description)
            if len(quadrants) >= 4:
                svg = self.generate_matrix(quadrants[:4], title)
            else:
                svg = self.generate_matrix([
                    "High Impact, High Effort",
                    "High Impact, Low Effort", 
                    "Low Impact, High Effort",
                    "Low Impact, Low Effort"
                ], title or "Priority Matrix")
        
        elif diagram_type == DiagramType.CYCLE:
            # Extract cycle stages
            stages = re.findall(r'(?:\d+\.\s*|→\s*|>\s*|\*\s*)([^→\n,]+)', description)
            if not stages:
                stages = [s.strip() for s in description.split('\n') if s.strip()]
            svg = self.generate_cycle(stages[:8], title)
        
        elif diagram_type == DiagramType.COMPARISON:
            # Extract left vs right comparison
            parts = re.split(r'\s+(?:vs\.?|versus|compared to)\s+', description, flags=re.IGNORECASE)
            if len(parts) >= 2:
                left_items = [s.strip() for s in parts[0].split(',')]
                right_items = [s.strip() for s in parts[1].split(',')]
                svg = self.generate_comparison(
                    {"title": left_items[0] if left_items else "Option A", "items": left_items[1:] if len(left_items) > 1 else left_items},
                    {"title": right_items[0] if right_items else "Option B", "items": right_items[1:] if len(right_items) > 1 else right_items},
                    title
                )
            else:
                svg = self.generate_comparison(
                    {"title": "Option A", "items": ["Feature 1", "Feature 2"]},
                    {"title": "Option B", "items": ["Feature 1", "Feature 2"]},
                    title or "Comparison"
                )
        
        elif diagram_type == DiagramType.PROCESS:
            # Extract process steps
            steps = re.findall(r'(?:\d+\.\s*|→\s*|>\s*|\*\s*)([^→\n]+)', description)
            if not steps:
                steps = [s.strip() for s in description.split('\n') if s.strip()]
            svg = self.generate_process(steps[:8], title)
        
        else:
            # Generic conceptual diagram
            components = [s.strip() for s in description.split('\n') if s.strip()][:6]
            svg = self.generate_framework([{"name": c} for c in components], title)
        
        # Save to file
        if save:
            cache_path = self._get_cache_path(description, diagram_type.value)
            with open(cache_path, 'w') as f:
                f.write(svg)
            print(f"      ✅ Saved: {os.path.basename(cache_path)}")
            return cache_path
        
        return svg


# Export for easy use
def get_visualization_service(**kwargs) -> VisualizationService:
    """Factory function for visualization service."""
    return VisualizationService(**kwargs)


if __name__ == "__main__":
    print("Testing Visualization Service...")
    
    service = VisualizationService(scheme="south_sudan")
    
    # Test flowchart
    print("\n1. Testing Flowchart...")
    service.create_diagram(
        "1. Identify research problem\n2. Literature review\n3. Methodology design\n4. Data collection\n5. Analysis\n6. Conclusions",
        title="Research Process"
    )
    
    # Test timeline
    print("\n2. Testing Timeline (Peace Process)...")
    service.create_diagram(
        "2005: CPA signed\n2011: Independence\n2013: Civil war begins\n2015: ARCSS\n2018: R-ARCSS",
        diagram_type=DiagramType.TIMELINE,
        title="South Sudan Peace Process"
    )
    
    # Test org chart
    print("\n3. Testing Government Structure...")
    service.generate_south_sudan_government_structure()
    
    # Test states legend
    print("\n4. Testing States Legend...")
    path = service._get_cache_path("states", "legend")
    with open(path, 'w') as f:
        f.write(service.generate_south_sudan_states_map_legend())
    print(f"   Saved: {path}")
    
    print("\n✅ All tests complete! Check output/diagrams/")
