"""
Intelligent PlantUML Generator
==============================

Automatically varies designs, colors, and diagram types based on content.
No monotonous styling - each diagram is unique and contextually appropriate!
"""

import hashlib
import re
from typing import Optional, Tuple


class IntelligentPlantUMLGenerator:
    """Generate varied, beautiful PlantUML diagrams automatically."""
    
    # Color palettes for variety
    COLOR_PALETTES = [
        # Academic Blues
        {'primary': '#2c3e50', 'secondary': '#3498db', 'accent': '#5dade2', 'danger': '#e74c3c'},
        # Professional Greens
        {'primary': '#16a085', 'secondary': '#27ae60', 'accent': '#2ecc71', 'danger': '#e67e22'},
        # Conflict Reds/Purples
        {'primary': '#8e44ad', 'secondary': '#9b59b6', 'accent': '#e74c3c', 'danger': '#c0392b'},
        # Corporate Grays
        {'primary': '#34495e', 'secondary': '#7f8c8d', 'accent': '#95a5a6', 'danger': '#e74c3c'},
        # Warm Orange/Browns
        {'primary': '#d35400', 'secondary': '#e67e22', 'accent': '#f39c12', 'danger': '#c0392b'},
        # Cool Teals
        {'primary': '#16a085', 'secondary': '#1abc9c', 'accent': '#48c9b0', 'danger': '#e74c3c'},
    ]
    
    def __init__(self):
        pass
    
    def _get_content_hash(self, text: str) -> int:
        """Generate numeric hash from content for deterministic variety."""
        return int(hashlib.md5(text.encode()).hexdigest()[:8], 16)
    
    def _select_palette(self, description: str) -> dict:
        """Select color palette based on content hash."""
        hash_val = self._get_content_hash(description)
        return self.COLOR_PALETTES[hash_val % len(self.COLOR_PALETTES)]
    
    def _detect_diagram_type(self, description: str) -> str:
        """Intelligently detect best diagram type from description."""
        desc_lower = description.lower()
        
        # Mind Map - for concepts, ideas, themes
        if any(word in desc_lower for word in ['concept', 'idea', 'theme', 'element', 'aspect', 'factor']):
            return 'mindmap'
        
        # WBS (Work Breakdown Structure) - for tasks, activities, components
        if any(word in desc_lower for word in ['task', 'activity', 'phase', 'stage', 'component']):
            return 'wbs'
        
        # Sequence - for processes, steps, timeline
        if any(word in desc_lower for word in ['process', 'step', 'sequence', 'timeline', 'flow']):
            return 'sequence'
        
        # Network - for interconnected systems
        if any(word in desc_lower for word in ['network', 'connection', 'interconnect', 'relationship']):
            return 'network'
        
        # Default to standard diagram with special treatment for hierarchies/conflicts
        return 'standard'
    
    def generate_intelligent_plantuml(self, description: str) -> str:
        """Generate PlantUML code with intelligent design choices."""
        
        # Select palette and diagram type
        palette = self._select_palette(description)
        diagram_type = self._detect_diagram_type(description)
        
        # Extract components from description
        components = self._extract_components(description)
        
        if diagram_type == 'mindmap':
            return self._generate_mindmap(description, components, palette)
        elif diagram_type == 'wbs':
            return self._generate_wbs(description, components, palette)
        elif diagram_type == 'sequence':
            return self._generate_sequence(description, components, palette)
        else:
            return self._generate_standard(description, components, palette)
    
    def _extract_components(self, description: str) -> list:
        """Extract key components from description."""
        # Look for capitalized phrases or quoted text
        components = re.findall(r'THE [A-Z\s]+(?=[,\.]|$)', description)
        if not components:
            # Split by common delimiters
            components = [c.strip() for c in re.split(r'[,;]|\sand\s', description) if len(c.strip()) > 10]
        return components[:6]  # Max 6 components
    
    def _generate_mindmap(self, description: str, components: list, palette: dict) -> str:
        """Generate a mind map diagram."""
        title = description.split('.')[0][:50] if '.' in description else "Concept Map"
        
        puml = [
            "@startmindmap",
            f"skinparam backgroundColor white",
            f"skinparam shadowing true",
            "",
            f"* {title}",
        ]
        
        for i, comp in enumerate(components):
            side = "left" if i % 2 == 0 else "right"
            color = palette['primary'] if i % 2 == 0 else palette['secondary']
            puml.append(f"**[#{color}] {comp.strip()}")
        
        puml.append("@endmindmap")
        return '\n'.join(puml)
    
    def _generate_wbs(self, description: str, components: list, palette: dict) -> str:
        """Generate Work Breakdown Structure."""
        title = description.split('.')[0][:50] if '.' in description else "Structure"
        
        puml = [
            "@startwbs",
            f"skinparam backgroundColor white",
            f"skinparam shadowing true",
            "",
            f"* {title}",
        ]
        
        for comp in components:
            puml.append(f"** {comp.strip()}")
        
        puml.append("@endwbs")
        return '\n'.join(puml)
    
    def _generate_sequence(self, description: str, components: list, palette: dict) -> str:
        """Generate sequence/flow diagram."""
        # Use standard rectangle-based flow
        return self._generate_standard(description, components, palette)
    
    def _generate_standard(self, description: str, components: list, palette: dict) -> str:
        """Generate standard hierarchy with varied colors."""
        hash_val = self._get_content_hash(description)
        
        puml = [
            "@startuml",
            "",
            "' Auto-generated styling",
            "skinparam shadowing true",
            f"skinparam backgroundColor white",
            f"skinparam roundcorner {15 + (hash_val % 10)}",  # Vary corner radius
            "",
            "skinparam rectangle {",
            f"    BorderColor {palette['primary']}",
            f"    BorderThickness {2 + (hash_val % 2)}",  # Vary thickness
            "    FontColor white",
            f"    FontSize {12 + (hash_val % 4)}",  # Vary font size
            "    FontStyle bold",
            "}",
            "",
            "skinparam arrow {",
            f"    Color {palette['primary']}",
            f"    Thickness {2 + (hash_val % 3)}",
            "}",
            "",
        ]
        
        # Add components with varied colors
        colors = [palette['primary'], palette['secondary'], palette['accent'], palette['danger']]
        for i, comp in enumerate(components):
            color = colors[i % len(colors)]
            alias = f"comp{i}"
            puml.append(f"rectangle \"{comp.strip()}\" as {alias} {color}")
        
        puml.append("")
        
        # Add connections
        for i in range(len(components) - 1):
            # Vary connection style
            if 'feedback' in description.lower() or 'resistance' in description.lower():
                # Add bidirectional for feedback
                puml.append(f"comp{i} -down-> comp{i+1}")
                if i > 0 and (hash_val + i) % 3 == 0:
                    puml.append(f"comp{i+1} -[dashed]up-> comp{i}")
            else:
                puml.append(f"comp{i} -down-> comp{i+1}")
        
        puml.append("")
        puml.append("@enduml")
        return '\n'.join(puml)


# Test the intelligent generator
if __name__ == "__main__":
    gen = IntelligentPlantUMLGenerator()
    
    # Test with Sudan framework
    desc1 = "THE ELITE CORE, THE PERIPHERY, INSTRUMENTAL VIOLENCE, HUMANITARIAN CATASTROPHE with resistance feedback"
    print("=== Test 1: Conflict Framework ===")
    print(gen.generate_intelligent_plantuml(desc1))
    print()
    
    # Test with concept map
    desc2 = "Key concepts include democracy, governance, accountability, transparency, participation"
    print("=== Test 2: Concept Map ===")
    print(gen.generate_intelligent_plantuml(desc2))
