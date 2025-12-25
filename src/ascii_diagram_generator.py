"""
ASCII Art Diagram Generator
============================

Generates clean, professional diagrams from ASCII art.
Converts ASCII diagrams to high-quality PNG images.

This approach gives you:
- Full control over appearance
- Clean, readable output
- Professional academic look
- Easy to edit
- No weird AI generation
"""

import os
import re
import time
import hashlib
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import Rectangle, FancyBboxPatch, FancyArrowPatch
from matplotlib.font_manager import FontProperties
from typing import List, Dict, Optional, Tuple
from pathlib import Path
import numpy as np
from pathlib import Path
from typing import Optional, List, Tuple
import hashlib


class ASCIIDiagramGenerator:
    """Convert ASCII art to professional PNG diagrams."""
    
    PALETTES = [
        {'bg': '#f5faff', 'primary': '#3182ce', 'accent': '#2c5282', 'border': '#bee3f8', 'text': '#1a365d'},
        {'bg': '#f0fff4', 'primary': '#38a169', 'accent': '#276749', 'border': '#c6f6d5', 'text': '#22543d'},
        {'bg': '#fffaf0', 'primary': '#dd6b20', 'accent': '#9c4221', 'border': '#feebc8', 'text': '#744210'},
        {'bg': '#faf5ff', 'primary': '#805ad5', 'accent': '#553c9a', 'border': '#e9d8fd', 'text': '#322659'},
        {'bg': '#fff5f5', 'primary': '#e53e3e', 'accent': '#9b2c2c', 'border': '#fed7d7', 'text': '#742a2a'},
    ]
    
    COLORS = {
        'primary': '#2d3748',
        'secondary': '#4a5568',
        'black': '#1a202c',
        'white': '#ffffff'
    }
    
    def __init__(self, output_dir: str = "generated_diagrams"):
        """Initialize generator."""
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
    

    def get_ascii_blueprint(self, description: str) -> str:
        """Get only the ASCII string representing the diagram structure."""
        return self._create_ascii_diagram(description)
    
    def _create_ascii_diagram(self, description: str) -> str:
        """Create ASCII representation based on description content."""
        desc_lower = description.lower()
        
        # Detect diagram type from content
        if 'cycle' in desc_lower or 'circular' in desc_lower or 'loop' in desc_lower:
            return self._create_cycle_ascii(description)
        elif 'timeline' in desc_lower or 'year' in desc_lower or 'date' in desc_lower:
            return self._create_timeline_ascii(description)
        elif 'compare' in desc_lower or 'vs' in desc_lower or 'versus' in desc_lower:
            return self._create_comparison_ascii(description)
        elif 'hierarchy' in desc_lower or 'level' in desc_lower or 'tree' in desc_lower:
            return self._create_hierarchy_ascii(description)
        elif 'framework' in desc_lower or 'integration' in desc_lower or 'system' in desc_lower:
            return self._create_framework_ascii(description)
        else:
            return self._create_flowchart_ascii(description)
    
    def _create_flowchart_ascii(self, description: str) -> str:
        """Create flowchart ASCII art."""
        # Extract steps from description
        steps = self._extract_steps(description)
        
        if not steps:
            steps = ['Start', 'Process', 'Decision', 'End']
        
        # Build ASCII flowchart
        lines = []
        lines.append("┌──────────────┐")
        lines.append("│   START      │")
        lines.append("└──────┬───────┘")
        lines.append("       │")
        
        for i, step in enumerate(steps[:4]):  # Limit to 4 steps
            step_text = step[:12].center(12)
            lines.append("       ↓")
            lines.append(f"┌──────────────┐")
            lines.append(f"│ {step_text} │")
            lines.append(f"└──────┬───────┘")
            if i < len(steps) - 1:
                lines.append("       │")
        
        lines.append("       ↓")
        lines.append("┌──────────────┐")
        lines.append("│   END        │")
        lines.append("└──────────────┘")
        
        return "\n".join(lines)
    
    def _create_cycle_ascii(self, description: str) -> str:
        """Create cycle/circular ASCII art (up to 6 steps)."""
        steps = self._extract_steps(description)
        
        if not steps:
            steps = ['Plan', 'Execute', 'Monitor', 'Reflect', 'Observe', 'Refine']
        
        def gs(idx, default):
            return steps[idx][:10].center(10) if len(steps) > idx else default.center(10)

        lines = []
        lines.append("")
        # Top Box
        lines.append("           ┌─────────────┐")
        lines.append(f"           │ {gs(0, 'Start')}  │")
        lines.append("           └──────┬──────┘")
        lines.append("                  │")
        
        # Branch to 2 or 3 items
        if len(steps) >= 3:
            lines.append("   ┌──────────────┼──────────────┐")
            lines.append("   │              │              │")
            
            # Middle Row
            s1 = gs(1, "Input")
            s2 = gs(2, "Process")
            s3 = gs(3, "Action")
            
            lines.append(f"┌──▼───────┐  ┌──▼───────┐  ┌──▼───────┐")
            lines.append(f"│ {s1} │  │ {s2} │  │ {s3} │")
            lines.append(f"└────┬─────┘  └────┬─────┘  └────┬─────┘")
            
            # Re-merge to Bottom
            lines.append("     │             │             │")
            lines.append("     └─────────────┼─────────────┘")
            
            if len(steps) > 4:
                lines.append("                  │")
                s4 = (steps[4][:8] if len(steps) > 4 else "").center(8)
                s5 = (steps[5][:8] if len(steps) > 5 else "").center(8)
                lines.append(f"           ┌──────▼──────┐")
                lines.append(f"           │ {s4} / {s5} │")
                lines.append(f"           └──────┬──────┘")
            else:
                lines.append("                  │")
                lines.append("           ┌──────▼──────┐")
                lines.append("           │   REVIEW    │")
                lines.append("           └──────┬──────┘")
                
            lines.append("                  │")
            lines.append("              (Back to start)")
        else:
            # Simple 2-step loop
            lines.append("                  ↓")
            lines.append("           ┌─────────────┐")
            lines.append("           │   " + (steps[1][:8] if len(steps) > 1 else "End").center(8) + "   │")
            lines.append("           └──────┬──────┘")
            lines.append("                  │")
            lines.append("              (Back to start)")
            
        return "\n".join(lines)
    
    def _create_timeline_ascii(self, description: str) -> str:
        """Create timeline ASCII art."""
        # Extract years from description
        years = self._extract_years(description)
        
        if not years:
            years = ['2020', '2021', '2022', '2023']
        
        lines = []
        lines.append("")
        lines.append("Timeline of Events:")
        lines.append("")
        lines.append("─" * (len(years) * 12))
        
        for year in years[:4]:  # Limit to 4 timeline points
            lines.append(f"   {year}")
        
        lines.append("─" * (len(years) * 12))
        lines.append("")
        
        return "\n".join(lines)
    
    def _create_comparison_ascii(self, description: str) -> str:
        """Create comparison ASCII art."""
        lines = []
        lines.append("")
        lines.append("┌──────────────┐     ┌──────────────┐")
        lines.append("│   OPTION A   │     │   OPTION B   │")
        lines.append("├──────────────┤     ├──────────────┤")
        lines.append("│ • Feature 1  │     │ • Feature 1  │")
        lines.append("│ • Feature 2  │     │ • Feature 2  │")
        lines.append("└──────────────┘     └──────────────┘")
        lines.append("")
        
        return "\n".join(lines)
    
    def _create_hierarchy_ascii(self, description: str) -> str:
        """Create hierarchy/tree ASCII art."""
        lines = []
        lines.append("")
        lines.append("                    ┌────────────┐")
        lines.append("                    │   TOP      │")
        lines.append("                    └────┬───────┘")
        lines.append("                         │")
        lines.append("         ┌───────────────┼───────────────┐")
        lines.append("         │               │               │")
        lines.append("    ┌────▼────┐     ┌────▼────┐     ┌────▼────┐")
        lines.append("    │ MIDDLE  │     │ MIDDLE  │     │ MIDDLE  │")
        lines.append("    └────┬────┘     └────┬────┘     └────┬────┘")
        lines.append("         │               │               │")
        lines.append("    ┌────▼────┐     ┌────▼────┐     ┌────▼────┐")
        lines.append("    │ BOTTOM  │     │ BOTTOM  │     │ BOTTOM  │")
        lines.append("    └─────────┘     └─────────┘     └─────────┘")
        lines.append("")
        
        return "\n".join(lines)
    
    def _create_framework_ascii(self, description: str) -> str:
        """Create dynamic framework ASCII art."""
        steps = self._extract_steps(description)
        
        def gs(idx, default):
            return steps[idx][:13].center(13) if len(steps) > idx else default.center(13)

        lines = []
        lines.append("")
        lines.append("     ┌─────────────┐")
        lines.append(f"     │ {gs(0, 'System A')} │")
        lines.append("     └──────┬──────┘")
        lines.append("            │")
        lines.append("┌───────────┴───────────┐")
        lines.append("│                       │")
        lines.append("│   ┌─────────────┐     │")
        lines.append(f"│   │ {gs(1, 'Bridge')}   │     │")
        lines.append("│   └─────────────┘     │")
        lines.append("│                       │")
        lines.append("└───────────┬───────────┘")
        lines.append("            │")
        lines.append("     ┌──────▼──────┐")
        lines.append(f"     │ {gs(2, 'System B')} │")
        lines.append("     └──────┬──────┘")
        lines.append("            │")
        lines.append("            ↓")
        lines.append("     ┌──────────────┐")
        lines.append(f"     │ {gs(3, 'Output')}    │")
        lines.append("     └──────────────┘")
        lines.append("")
        
        return "\n".join(lines)
        
        return "\n".join(lines)
    
    def _create_horizontal_framework_ascii(self, description: str) -> str:
        """Create horizontal, branched framework ASCII art."""
        steps = self._extract_steps(description)
        if not steps:
            steps = ['Input', 'Strategy', 'Output']
            
        lines = []
        lines.append("")
        
        # Header/Root
        root = (steps[0][:15]).center(15)
        lines.append(f"          ┌───────────────┐")
        lines.append(f"          │ {root} │")
        lines.append(f"          └───────┬───────┘")
        lines.append(f"                  │")
        
        # Horizontal branching
        if len(steps) > 1:
            # Create a horizontal bar
            lines.append("   ┌──────────────┼──────────────┐")
            lines.append("   │              │              │")
            
            # Branches
            b1 = (steps[1][:10] if len(steps) > 1 else "").center(10)
            b2 = (steps[2][:10] if len(steps) > 2 else "").center(10)
            b3 = (steps[3][:10] if len(steps) > 3 else "Process").center(10)
            
            lines.append(f"┌──▼───────┐  ┌──▼───────┐  ┌──▼───────┐")
            lines.append(f"│ {b1} │  │ {b2} │  │ {b3} │")
            lines.append(f"└──────────┘  └──────────┘  └──────────┘")
            
        lines.append("")
        return "\n".join(lines)
    
    def _extract_steps(self, description: str) -> List[str]:
        """
        Intelligently extract steps from a complex, multi-sentence academic description.
        Logic:
        1. Look for explicit numbering (1., 2., (a), (b))
        2. Look for sequence keywords (First, then, finally, next)
        3. Look for colon-separated lists
        4. Fallback: Split by sentences if short enough
        """
        import re
        
        # 0. Clean the description first
        clean_desc = re.sub(r'^(A professional|An academic|A diagram|Figure|Image showing).*?:\s*', '', description, flags=re.IGNORECASE)
        
        # 1. Explicit Numbering (1. Step, 2. Step)
        numbered_steps = re.findall(r'(?:^|\s)(?:\d+\.|[\(]\d+[\)]|[a-zA-Z]\.)\s+([^,.;]+)', clean_desc)
        if len(numbered_steps) >= 3:
            return [s.strip() for s in numbered_steps[:6]]
            
        # 2. Sequence Keywords (First X, then Y, finally Z)
        if any(w in clean_desc.lower() for w in ['first', 'then', 'finally', 'subsequently']):
            # Split by common delimiters then filter by keywords or position
            parts = re.split(r'[,.;]\s+(?:then|next|finally|subsequently|after that)\s*', clean_desc, flags=re.IGNORECASE)
            if len(parts) >= 3:
                return [p.strip() for p in parts[:6]]

        # 3. Colon/Semicolon Lists (The process involves: Input; Process; Output)
        if ':' in clean_desc:
            list_part = clean_desc.split(':', 1)[1]
            items = re.split(r'[;]', list_part) # Semicolons are strong separators
            if len(items) >= 3:
                return [i.strip() for i in items[:6]]
            
            # Comma lists only if explicit "includes", "steps", "stages"
            if any(w in clean_desc.lower() for w in ['include', 'step', 'stage', 'phase']):
                items = re.split(r',', list_part)
                if len(items) >= 3:
                    return [i.strip() for i in items[:6]]

        # 4. Fallback: Intelligent Sentence Splitting
        sentences = re.split(r'[.]\s+', clean_desc)
        clean_sentences = [
            s.strip() for s in sentences 
            if len(s) > 3 
            and not any(x in s.lower() for x in ['diagram', 'chart', 'showing', 'figure'])
        ]
        
        if len(clean_sentences) >= 3:
            return clean_sentences[:5]
            
        # Final Fallback: Just return the whole thing as one step (renderer will wrap it)
        return [clean_desc[:50] + "..."]
    
    def _extract_years(self, description: str) -> List[str]:
        """Extract year references from description."""
        import re
        years = re.findall(r'(20\d{2})', description)
        return sorted(list(set(years)))[:10]
    
    def generate_from_ascii(self, description: str, filename: Optional[str] = None) -> Optional[str]:
        """
        Generate professional diagram from ASCII representation in description.
        Logic: Extract components and render them professionally using Matplotlib
        instead of just a single text box.
        """
        # 1. Generate unique filename based on description if not provided
        if not filename or filename == "diagram.png":
            filename = self._get_unique_filename(description)
        # 1. Determine diagram type
        desc_lower = description.lower()
        
        # 2. Extract discrete steps/items
        steps = self._extract_steps(description)
        if not steps:
            # Fallback to raw text box if no discrete steps found
            ascii_art = self.get_ascii_blueprint(description)
            return self._ascii_to_png(ascii_art, description, filename)

        # 3. Choose specialized renderer with content-aware palette
        h = hashlib.md5(description.encode()).hexdigest()
        seed = int(h[:8], 16)
        palette = self.PALETTES[seed % len(self.PALETTES)]
        
        if any(w in desc_lower for w in ['cycle', 'loop', 'iterative']):
            return self._render_cycle_python(steps, description, filename, palette)
        elif any(w in desc_lower for w in ['hierarchy', 'tree', 'org', 'structure']):
            return self._render_hierarchy_python(steps, description, filename, palette)
        elif any(w in desc_lower for w in ['layer', 'stack', 'tier', 'pyramid']):
            return self._render_layered_python(steps, description, filename, palette)
        elif any(w in desc_lower for w in ['framework', 'model', 'concept', 'system', 'matrix', 'quadrant']):
            return self._render_framework_python(steps, description, filename, palette)
        else:
            # Default to flowchart/horizontal flow
            return self._render_flow_python(steps, description, filename, palette)

    def _render_framework_python(self, steps: List[str], description: str, filename: str, palette: dict = None) -> Optional[str]:
        """Render a professional tree-structured framework with logical branching."""
        try:
            palette = palette or self.PALETTES[0]
            
            # Determine layout based on step count
            num_steps = len(steps)
            if num_steps <= 3:
                fig, ax = plt.subplots(figsize=(10, 7), dpi=150)
            else:
                fig, ax = plt.subplots(figsize=(12, 8), dpi=150)
                
            fig.patch.set_facecolor('white')
            ax.set_xlim(0, 1)
            ax.set_ylim(0, 1)
            ax.axis('off')

            # Extract title from description
            title = description.split(':')[0][:50] if ':' in description else "Framework Model"
            
            # 1. ROOT NODE at top center
            root_y = 0.88
            self._draw_box(ax, 0.5, root_y, title, color=palette['primary'], 
                          text_color='white', bold=True, width=28, palette=palette)
            
            if num_steps == 0:
                output_path = self.output_dir / self._get_unique_filename(filename)
                plt.savefig(output_path, dpi=150, bbox_inches='tight', facecolor='white')
                plt.close()
                return str(output_path)
            
            # 2. Draw vertical trunk down from root
            trunk_y_bottom = 0.65
            ax.plot([0.5, 0.5], [trunk_y_bottom, root_y - 0.08], 
                   lw=3, color=palette['primary'], zorder=1, solid_capstyle='round')
            
            # 3. CHILD NODES - Arrange horizontally
            child_y = 0.45
            
            # Calculate spacing
            if num_steps == 1:
                x_positions = [0.5]
            elif num_steps == 2:
                x_positions = [0.3, 0.7]
            elif num_steps == 3:
                x_positions = [0.2, 0.5, 0.8]
            elif num_steps == 4:
                x_positions = [0.15, 0.38, 0.62, 0.85]
            else:  # 5+
                margin = 0.1
                span = 1.0 - (2 * margin)
                x_positions = [margin + (i * span / (num_steps - 1)) for i in range(num_steps)]
            
            # Draw horizontal line connecting children (if more than 1)
            if num_steps > 1:
                ax.plot([x_positions[0], x_positions[-1]], [trunk_y_bottom, trunk_y_bottom],
                       lw=2.5, color=palette['primary'], zorder=1, solid_capstyle='round')
            
            # Draw branches and child boxes
            for i, (x, step) in enumerate(zip(x_positions, steps)):
                # Vertical branch down to child
                branch_top = trunk_y_bottom
                branch_bottom = child_y + 0.08
                ax.plot([x, x], [branch_bottom, branch_top], 
                       lw=2.5, color=palette['primary'], zorder=1)
                
                # Small arrow pointing down to box
                ax.annotate('', xy=(x, branch_bottom), xytext=(x, branch_bottom + 0.03),
                           arrowprops=dict(arrowstyle='->', lw=2.5, color=palette['primary'],
                                         mutation_scale=18))
                
                # Child box
                box_color = palette['accent'] if i % 2 == 0 else palette['primary']
                self._draw_box(ax, x, child_y, step, color=box_color, 
                             text_color='white', width=16, palette=palette)

            output_path = self.output_dir / self._get_unique_filename(filename)
            plt.savefig(output_path, dpi=150, bbox_inches='tight', facecolor='white')
            plt.close()
            return str(output_path)
        except Exception as e:
            print(f"Error in Python Framework render: {e}")
            return None

    def _render_layered_python(self, steps: List[str], description: str, filename: str, palette: dict = None) -> Optional[str]:
        """Render a professional layered stack/pyramid diagram."""
        try:
            palette = palette or self.PALETTES[0]
            fig, ax = plt.subplots(figsize=(10, 8), dpi=150)
            ax.set_xlim(0, 1)
            ax.set_ylim(0, 1)
            ax.axis('off')

            num_steps = len(steps)
            # Reverse steps so index 0 is at the bottom (foundational)
            steps = steps[::-1]
            
            # Draw layers from bottom up
            layer_height = 0.7 / num_steps
            for i, step in enumerate(steps):
                y_pos = 0.15 + (i * layer_height)
                # Width gets smaller as we go up (pyramidal effect)
                width = 0.8 - (i * 0.4 / max(1, num_steps-1)) if num_steps > 1 else 0.8
                
                # Use alternating colors from palette logic
                box_color = palette['primary'] if i % 2 == 0 else palette['accent']
                
                # Draw the layer as a rectangle
                box_x = 0.5 - (width/2)
                rect = FancyBboxPatch((box_x, y_pos), width, layer_height * 0.9,
                                     boxstyle="round,pad=0.02,rounding_size=0.1",
                                     edgecolor=palette['border'], facecolor=box_color, alpha=1.0)
                ax.add_patch(rect)
                
                # Add text label (Spelling Perfect!)
                ax.text(0.5, y_pos + (layer_height*0.45), step.upper(),
                        ha='center', va='center', fontweight='bold', fontsize=10, color='white')

            # Add Title at top
            title = description.split(':')[0][:60] if ':' in description else "Tiered Framework"
            ax.text(0.5, 0.92, title, ha='center', fontweight='bold', fontsize=14, color=palette['primary'])

            output_path = self.output_dir / self._get_unique_filename(filename)
            plt.savefig(output_path, dpi=150, bbox_inches='tight', facecolor='white')
            plt.close()
            return str(output_path)
        except Exception as e:
            print(f"Error in Python Layered render: {e}")
            return None

    def _render_cycle_python(self, steps: List[str], description: str, filename: str, palette: dict = None) -> Optional[str]:
        """Render a professional circular cycle diagram."""
        try:
            palette = palette or self.PALETTES[0]
            fig, ax = plt.subplots(figsize=(8, 8), dpi=150)
            ax.set_xlim(0, 1)
            ax.set_ylim(0, 1)
            ax.axis('off')
            
            num_steps = len(steps)
            center_x, center_y = 0.5, 0.5
            radius = 0.3
            
            for i, step in enumerate(steps):
                # Calculate position (starting from top, clockwise)
                angle = (2 * np.pi * i / num_steps) - (np.pi / 2)
                x = center_x + radius * np.cos(angle)
                y = center_y - radius * np.sin(angle)
                
                # Draw box with palette accent
                self._draw_box(ax, x, y, step, color=palette['primary'], text_color='white', width=12, palette=palette)
                
                # Draw curved arrow to next
                if num_steps > 1:
                    next_angle = (2 * np.pi * (i + 1) / num_steps) - (np.pi / 2)
                    x_next = center_x + radius * np.cos(next_angle)
                    y_next = center_y - radius * np.sin(next_angle)
                    
                    # Connection point adjustments to make arrows touch boundary
                    ax.annotate('', xy=(x_next, y_next), xytext=(x, y),
                                arrowprops=dict(arrowstyle='-|>', lw=2.5, color=palette['primary'], 
                                                connectionstyle=f"arc3,rad={0.6/num_steps}", 
                                                shrinkA=35, shrinkB=35, mutation_scale=20, 
                                                fc=palette['primary']))

            output_path = self.output_dir / self._get_unique_filename(filename)
            plt.savefig(output_path, dpi=150, bbox_inches='tight', facecolor='white')
            plt.close()
            return str(output_path)
        except Exception as e:
            print(f"Error in Python Cycle render: {e}")
            return None

    def _render_hierarchy_python(self, steps: List[str], description: str, filename: str, palette: dict = None) -> Optional[str]:
        """Render a professional vertical hierarchy/tree diagram."""
        try:
            palette = palette or self.PALETTES[0]
            fig, ax = plt.subplots(figsize=(10, 8), dpi=150)
            ax.set_xlim(0, 1)
            ax.set_ylim(0, 1)
            ax.axis('off')

            num_steps = len(steps)
            
            # Draw Root (Level 0)
            title = description.split(':')[0][:60] if ':' in description else "Hierarchical Model"
            self._draw_box(ax, 0.5, 0.9, title, color=palette['primary'], text_color='white', bold=True, width=25, palette=palette)
            
            # Draw Children (Level 1)
            if num_steps > 0:
                start_x = 0.1
                end_x = 0.9
                y_pos = 0.6
                
                # Trunk down
                ax.plot([0.5, 0.5], [0.72, 0.83], lw=2.5, color=palette['primary'], zorder=1)
                # Horizontal bar
                if num_steps > 1:
                    ax.plot([start_x, end_x], [0.72, 0.72], lw=2.5, color=palette['primary'], zorder=1)
                
                for i, step in enumerate(steps):
                    x_pos = 0.5 if num_steps == 1 else start_x + (i * (end_x - start_x) / (num_steps - 1))
                    
                    # Vertical down to box
                    ax.plot([x_pos, x_pos], [0.68, 0.75], lw=2, color=palette['primary'], zorder=1)
                    # Arrow head
                    ax.annotate('', xy=(x_pos, 0.68), xytext=(x_pos, 0.72),
                                arrowprops=dict(arrowstyle='->', lw=2, color=palette['primary'], mutation_scale=15))
                    
                    self._draw_box(ax, x_pos, 0.6, step, color=palette['accent'], text_color='white', width=15, palette=palette)
                    
            output_path = self.output_dir / self._get_unique_filename(filename)
            plt.savefig(output_path, dpi=150, bbox_inches='tight', facecolor='white')
            plt.close()
            return str(output_path)
        except Exception as e:
            print(f"Error in Python Hierarchy render: {e}")
            return None
    def _render_flow_python(self, steps: List[str], description: str, filename: str, palette: dict = None) -> Optional[str]:
        """Render a clean horizontal process flow."""
        try:
            palette = palette or self.PALETTES[0]
            fig, ax = plt.subplots(figsize=(12, 3), dpi=150)
            ax.set_xlim(0, 1)
            ax.set_ylim(0, 1)
            ax.axis('off')
            
            num_steps = len(steps)
            for i, step in enumerate(steps):
                x_pos = (i + 0.5) / num_steps
                self._draw_box(ax, x_pos, 0.5, step, color=palette['primary'], text_color='white', width=18, palette=palette)
                
                if i < num_steps - 1:
                    next_x = (i + 1.5) / num_steps
                    ax.annotate('', xy=(next_x - 0.08, 0.5), xytext=(x_pos + 0.08, 0.5),
                                arrowprops=dict(arrowstyle='->', lw=2.5, color=palette['primary'], mutation_scale=20))

            output_path = self.output_dir / self._get_unique_filename(filename)
            plt.savefig(output_path, dpi=150, bbox_inches='tight', facecolor='white')
            plt.close()
            return str(output_path)
        except Exception as e:
            print(f"Error in Python Flow render: {e}")
            return None

    def _draw_box(self, ax, x, y, text, color='#3182ce', text_color='white', bold=False, width=20, palette=None):
        """Helper to draw a professional styled box with wrapped text and professional styling."""
        import textwrap
        wrapped_text = "\n".join(textwrap.wrap(text, width=width))
        
        # Use palette if provided for a richer look
        face_color = color
        edge_color = color
        if palette:
            edge_color = palette.get('border', color)
            
        # Draw a nicer box using FancyBboxPatch for consistent rounded corners
        box_width = 0.25 # Relative to axes
        box_height = 0.12 # Relative to axes
        
        ax.text(x, y, wrapped_text, ha='center', va='center',
                fontweight='bold' if bold else 'normal',
                fontsize=10,
                color=text_color,
                bbox=dict(
                    facecolor=face_color, 
                    edgecolor=edge_color, 
                    linewidth=2,
                    alpha=1.0,
                    boxstyle="round,pad=0.5,rounding_size=0.1"
                ),
                zorder=10,
                transform=ax.transAxes)

    def _ascii_to_png(self, ascii_art: str, description: str, filename: str) -> Optional[str]:
        """Fallback: Convert raw ASCII art to professional PNG image."""
        try:
            fig, ax = plt.subplots(figsize=(10, 7), dpi=150)
            fig.patch.set_facecolor('white')
            ax.set_facecolor('white')
            ax.axis('off')
            
            ax.text(
                0.5, 0.5,
                ascii_art,
                fontfamily='monospace',
                fontsize=9,
                verticalalignment='center',
                horizontalalignment='center',
                bbox=dict(
                    boxstyle='round,pad=0.8',
                    facecolor='white',
                    edgecolor=self.COLORS['primary'],
                    linewidth=2
                ),
                color=self.COLORS['black'],
                transform=ax.transAxes
            )
            
            title = description.split(':')[0][:50] if ':' in description else description[:50]
            ax.text(0.5, 0.95, title, transform=ax.transAxes,
                   fontsize=12, fontweight='bold', ha='center',
                   color=self.COLORS['primary'])
            
            output_path = self.output_dir / self._get_unique_filename(filename)
            plt.savefig(output_path, dpi=150, bbox_inches='tight')
            plt.close()
            return str(output_path)
        except Exception as e:
            print(f"Error converting ASCII to PNG: {e}")
            return None
    
    def _get_unique_filename(self, description: str, base_name: str = "diagram") -> str:
        """Generate unique filename using MD5 hash of description content."""
        content_hash = hashlib.md5(description.encode()).hexdigest()[:8]
        return f"{base_name}_{content_hash}.png"


# Pre-built ASCII diagrams for common scenarios

RESEARCH_FLOWCHART = """
┌────────────────┐
│  Problem       │
│  Formulation   │
└────────┬───────┘
         │
         ↓
┌────────────────┐
│  Literature    │
│  Review        │
└────────┬───────┘
         │
         ↓
┌────────────────┐
│  Methodology   │
│  Design        │
└────────┬───────┘
         │
         ↓
┌────────────────┐
│  Data          │
│  Collection    │
└────────┬───────┘
         │
         ↓
┌────────────────┐
│  Analysis &    │
│  Interpretation│
└────────┬───────┘
         │
         ↓
┌────────────────┐
│  Conclusions &  │
│  Publication    │
└────────────────┘
"""

ACTION_RESEARCH_CYCLE = """
           ┌──────────────┐
           │  Planning    │
           │  Research    │
           └──────┬───────┘
                  │
        ┌─────────┴─────────┐
        │                   │
   ┌────▼────┐         ┌────▼────┐
   │ Execute  │         │ Observe  │
   │ Changes  │         │ Outcomes │
   └────┬────┘         └────┬────┘
        │                   │
        └─────────┬─────────┘
                  │
           ┌──────▼──────┐
           │   Review    │
           │   & Refine  │
           └──────┬──────┘
                  │
              (Cycle back)
"""

THEORETICAL_FRAMEWORK = """
     ┌─────────────┐
     │  System A   │
     │ (Internal)  │
     └──────┬──────┘
            │
┌───────────┴───────────┐
│                       │
│   ┌─────────────┐     │
│   │  Integration│     │
│   │  Component  │     │
│   └─────────────┘     │
│                       │
└───────────┬───────────┘
            │
     ┌──────▼──────┐
     │  System B   │
     │ (External)  │
     └──────┬──────┘
            │
            ↓
     ┌──────────────┐
     │  Integrated  │
     │   Outcomes   │
     └──────────────┘
"""

QUALITATIVE_VS_QUANTITATIVE = """
┌──────────────────┐    ┌──────────────────┐
│  QUALITATIVE     │    │  QUANTITATIVE    │
├──────────────────┤    ├──────────────────┤
│ • Exploratory    │    │ • Confirmatory   │
│ • Descriptive    │    │ • Numerical      │
│ • Text-based     │    │ • Statistical    │
│ • Contextual     │    │ • Measurable     │
│ • Open-ended     │    │ • Structured     │
└──────────────────┘    └──────────────────┘

         Both approaches complement each other
           in comprehensive research design
"""
