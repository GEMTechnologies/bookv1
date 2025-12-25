"""
Smart Context-Aware Diagram Generator
======================================

Analyzes description text and generates relevant, context-aware diagrams.
Understands academic and research content, not just generic layouts.
"""

import os
import re
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle, Wedge
import numpy as np
from typing import List, Dict, Optional, Tuple
from pathlib import Path


class SmartDiagramGenerator:
    """Context-aware diagram generator that understands content."""
    
    COLORS = {
        'primary': '#1a365d',      # Dark blue
        'secondary': '#2c5282',    # Medium blue
        'accent': '#3182ce',       # Light blue
        'success': '#38a169',      # Green
        'warning': '#d69e2e',      # Orange
        'danger': '#e53e3e',       # Red
        'neutral': '#718096',      # Gray
        'light': '#e2e8f0',        # Light gray
    }
    
    def __init__(self, output_dir: str = "generated_diagrams"):
        """Initialize generator."""
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
    
    def generate_smart_diagram(self, description: str, diagram_type: str, 
                              filename: str = "diagram.png") -> Optional[str]:
        """
        Generate context-aware diagram based on description and type.
        
        Args:
            description: Detailed description of what to visualize
            diagram_type: Type of diagram (flowchart, framework, etc.)
            filename: Output filename
        
        Returns:
            Path to generated diagram
        """
        
        # Analyze description for keywords and structure
        keywords = self._extract_keywords(description)
        structure = self._extract_structure(description)
        
        if diagram_type.lower() == 'flowchart' or diagram_type.lower() == 'process':
            return self._generate_flowchart_smart(description, structure, filename)
        elif diagram_type.lower() == 'cycle':
            return self._generate_cycle_smart(description, structure, filename)
        elif diagram_type.lower() == 'timeline':
            return self._generate_timeline_smart(description, structure, filename)
        elif diagram_type.lower() == 'hierarchy':
            return self._generate_hierarchy_smart(description, structure, filename)
        elif diagram_type.lower() == 'comparison':
            return self._generate_comparison_smart(description, structure, filename)
        else:
            return self._generate_framework_smart(description, structure, filename)
    
    def _extract_keywords(self, text: str) -> List[str]:
        """Extract relevant keywords from description."""
        # Remove common words
        stop_words = {'the', 'a', 'an', 'and', 'or', 'but', 'is', 'are', 'to', 'from', 'in', 'of'}
        
        # Find capitalized words (likely concepts)
        words = re.findall(r'\b[A-Z][a-z]+\b', text)
        
        # Find technical terms (words followed by specific markers)
        technical = re.findall(r'\b([A-Za-z]+)(?:s?:|,|\s+(?:method|process|stage|phase|step))', text)
        
        all_keywords = set(words + technical)
        return [w for w in all_keywords if w.lower() not in stop_words]
    
    def _extract_structure(self, text: str) -> Dict:
        """Extract structural information from description."""
        structure = {
            'steps': [],
            'has_arrows': '->' in text or '→' in text,
            'is_cyclical': 'cycle' in text.lower() or 'circular' in text.lower() or 'loop' in text.lower(),
            'has_phases': 'phase' in text.lower() or 'stage' in text.lower(),
            'has_comparison': 'vs' in text.lower() or 'versus' in text.lower() or 'compare' in text.lower(),
            'is_hierarchical': 'hierarchy' in text.lower() or 'level' in text.lower() or 'top-down' in text.lower(),
            'has_timeline': 'year' in text.lower() or 'date' in text.lower() or '20' in text,
        }
        
        # Extract items separated by arrows, commas, or "and"
        items = re.split(r'(?:->|→|,|and)\s*', text)
        structure['steps'] = [item.strip() for item in items if item.strip() and len(item.strip()) > 2]
        
        return structure
    
    def _generate_flowchart_smart(self, description: str, structure: Dict, 
                                  filename: str) -> Optional[str]:
        """Generate smart flowchart with context awareness."""
        steps = structure['steps'][:8]  # Limit to 8 steps
        
        if not steps:
            # Fallback: create generic steps from keywords
            keywords = self._extract_keywords(description)
            steps = keywords[:5] if keywords else ["Input", "Process", "Output"]
        
        # Determine if research-related
        is_research = any(w.lower() in description.lower() 
                         for w in ['research', 'methodology', 'study', 'analysis', 'data', 'hypothesis'])
        
        fig, ax = plt.subplots(figsize=(10, max(5, len(steps) * 1.3)), dpi=150)
        ax.set_xlim(0, 10)
        ax.set_ylim(0, len(steps) * 1.6)
        ax.axis('off')
        
        # Title based on content
        if is_research:
            title = "Research Methodology Flowchart"
            color_scheme = [self.COLORS['primary'], self.COLORS['secondary']]
        else:
            title = "Process Flowchart"
            color_scheme = [self.COLORS['accent'], self.COLORS['success']]
        
        ax.text(5, len(steps) * 1.6 - 0.3, title, 
               ha='center', fontsize=13, fontweight='bold', color=self.COLORS['primary'])
        
        y_pos = len(steps) * 1.6 - 1
        
        for i, step in enumerate(steps):
            # Alternate colors
            fg_color = color_scheme[i % len(color_scheme)]
            
            # Box with rounded corners
            box = FancyBboxPatch(
                (0.5, y_pos - 0.4), 9, 0.8,
                boxstyle="round,pad=0.1",
                edgecolor=self.COLORS['primary'],
                facecolor=fg_color,
                linewidth=2,
                alpha=0.85
            )
            ax.add_patch(box)
            
            # Step number and text
            ax.text(1.2, y_pos, f"{i+1}", 
                   ha='center', va='center',
                   fontsize=10, fontweight='bold',
                   color='white',
                   bbox=dict(boxstyle='circle', facecolor=self.COLORS['primary'], alpha=0.9))
            
            ax.text(5, y_pos, step.strip()[:45], 
                   ha='center', va='center',
                   fontsize=10, fontweight='bold',
                   color='white', wrap=True)
            
            # Arrow to next
            if i < len(steps) - 1:
                arrow = FancyArrowPatch(
                    (5, y_pos - 0.5), (5, y_pos - 1.1),
                    arrowstyle='->', mutation_scale=30,
                    color=self.COLORS['primary'],
                    linewidth=2.5
                )
                ax.add_patch(arrow)
            
            y_pos -= 1.6
        
        plt.tight_layout()
        output_path = self.output_dir / filename
        plt.savefig(output_path, bbox_inches='tight', dpi=150, facecolor='white')
        plt.close()
        
        return str(output_path)
    
    def _generate_cycle_smart(self, description: str, structure: Dict, 
                             filename: str) -> Optional[str]:
        """Generate smart cycle diagram with context awareness."""
        steps = structure['steps'][:6]  # Limit to 6 for cycle
        
        if not steps:
            keywords = self._extract_keywords(description)
            steps = keywords[:4] if keywords else ["Phase 1", "Phase 2", "Phase 3", "Phase 4"]
        
        fig, ax = plt.subplots(figsize=(9, 9), dpi=150)
        ax.set_xlim(-1.5, 1.5)
        ax.set_ylim(-1.5, 1.5)
        ax.set_aspect('equal')
        ax.axis('off')
        
        # Determine if iterative
        is_iterative = any(w in description.lower() for w in ['iterate', 'repeat', 'continuous', 'feedback'])
        
        title = "Iterative Cycle" if is_iterative else "Cyclical Process"
        ax.text(0, 1.35, title, ha='center', fontsize=12, fontweight='bold', color=self.COLORS['primary'])
        
        # Draw circle sections
        n_steps = len(steps)
        angle_step = 360 / n_steps
        
        for i, step in enumerate(steps):
            angle = i * angle_step - 90  # Start at top
            rad = np.radians(angle)
            
            # Position on circle
            x = 0.8 * np.cos(rad)
            y = 0.8 * np.sin(rad)
            
            # Color rotation
            colors = [self.COLORS['accent'], self.COLORS['success'], 
                     self.COLORS['warning'], self.COLORS['secondary']]
            color = colors[i % len(colors)]
            
            # Draw circle for step
            circle = Circle((x, y), 0.3, facecolor=color, edgecolor=self.COLORS['primary'], 
                           linewidth=2, alpha=0.9, zorder=3)
            ax.add_patch(circle)
            
            # Text
            ax.text(x, y, f"{i+1}", ha='center', va='center', 
                   fontsize=10, fontweight='bold', color='white', zorder=4)
            
            # Step label
            label_angle = np.radians(angle)
            label_x = 1.2 * np.cos(label_angle)
            label_y = 1.2 * np.sin(label_angle)
            ax.text(label_x, label_y, step.strip()[:20], ha='center', va='center',
                   fontsize=8, fontweight='bold', color=self.COLORS['primary'])
            
            # Arrow to next
            next_angle = (i + 1) * angle_step - 90
            next_rad = np.radians(next_angle)
            next_x = 0.8 * np.cos(next_rad)
            next_y = 0.8 * np.sin(next_rad)
            
            # Calculate arrow start/end to be on circle edge
            start_x = 0.8 * np.cos(rad) + 0.2 * np.cos(rad + np.radians(15))
            start_y = 0.8 * np.sin(rad) + 0.2 * np.sin(rad + np.radians(15))
            end_x = 0.8 * np.cos(next_rad) - 0.2 * np.cos(next_rad + np.radians(15))
            end_y = 0.8 * np.sin(next_rad) - 0.2 * np.sin(next_rad + np.radians(15))
            
            arrow = FancyArrowPatch(
                (start_x, start_y), (end_x, end_y),
                arrowstyle='->', mutation_scale=20,
                color=self.COLORS['primary'],
                linewidth=2, zorder=1
            )
            ax.add_patch(arrow)
        
        plt.tight_layout()
        output_path = self.output_dir / filename
        plt.savefig(output_path, bbox_inches='tight', dpi=150, facecolor='white')
        plt.close()
        
        return str(output_path)
    
    def _generate_timeline_smart(self, description: str, structure: Dict, 
                                filename: str) -> Optional[str]:
        """Generate timeline with actual years/dates if available."""
        steps = structure['steps'][:8]
        
        # Try to extract years/dates
        years = re.findall(r'(19|20)\d{2}', description)
        
        fig, ax = plt.subplots(figsize=(12, 5), dpi=150)
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 3)
        ax.axis('off')
        
        ax.text(5, 2.7, "Timeline", ha='center', fontsize=12, fontweight='bold', 
               color=self.COLORS['primary'])
        
        # Draw timeline
        ax.plot([1, 9], [1.5, 1.5], 'k-', linewidth=2)
        
        # Add events
        n_events = min(len(steps), 6)
        x_positions = np.linspace(1.5, 8.5, n_events)
        
        for i, (x, step) in enumerate(zip(x_positions, steps[:n_events])):
            # Marker on timeline
            circle = Circle((x, 1.5), 0.15, facecolor=self.COLORS['accent'], 
                           edgecolor=self.COLORS['primary'], linewidth=2)
            ax.add_patch(circle)
            
            # Year or number
            if years and i < len(years):
                label = years[i]
            else:
                label = f"{i+1}"
            
            ax.text(x, 0.9, label, ha='center', fontsize=9, fontweight='bold',
                   color=self.COLORS['primary'])
            
            # Event description
            ax.text(x, 2.1, step.strip()[:20], ha='center', fontsize=8,
                   color=self.COLORS['secondary'], wrap=True)
        
        plt.tight_layout()
        output_path = self.output_dir / filename
        plt.savefig(output_path, bbox_inches='tight', dpi=150, facecolor='white')
        plt.close()
        
        return str(output_path)
    
    def _generate_hierarchy_smart(self, description: str, structure: Dict, 
                                 filename: str) -> Optional[str]:
        """Generate hierarchy/tree diagram."""
        steps = structure['steps'][:9]
        
        fig, ax = plt.subplots(figsize=(10, 8), dpi=150)
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 10)
        ax.axis('off')
        
        ax.text(5, 9.5, "Hierarchical Structure", ha='center', fontsize=12, 
               fontweight='bold', color=self.COLORS['primary'])
        
        # Top level
        if steps:
            box = FancyBboxPatch((3.5, 8), 3, 0.6, boxstyle="round,pad=0.05",
                               edgecolor=self.COLORS['primary'],
                               facecolor=self.COLORS['accent'],
                               linewidth=2, alpha=0.9)
            ax.add_patch(box)
            ax.text(5, 8.3, steps[0].strip()[:25], ha='center', va='center',
                   fontsize=9, fontweight='bold', color='white')
        
        # Middle levels
        middle_steps = steps[1:min(4, len(steps))]
        x_positions = np.linspace(1.5, 8.5, len(middle_steps))
        
        for x, step in zip(x_positions, middle_steps):
            # Line from top
            ax.plot([5, x], [8, 6.5], 'k-', linewidth=1.5, alpha=0.6)
            
            # Box
            box = FancyBboxPatch((x-0.9, 6), 1.8, 0.4, boxstyle="round,pad=0.05",
                               edgecolor=self.COLORS['secondary'],
                               facecolor=self.COLORS['success'],
                               linewidth=1.5, alpha=0.8)
            ax.add_patch(box)
            ax.text(x, 6.2, step.strip()[:15], ha='center', va='center',
                   fontsize=8, fontweight='bold', color='white')
        
        # Bottom level
        bottom_steps = steps[4:min(9, len(steps))]
        if bottom_steps:
            x_bottom = np.linspace(0.8, 9.2, len(bottom_steps))
            for x, step in zip(x_bottom, bottom_steps):
                # Line from middle
                closest_middle_x = x_positions[min(len(x_positions)-1, int((x-1.5)/(8.5-1.5)*len(x_positions)))]
                ax.plot([closest_middle_x, x], [6, 4.5], 'k-', linewidth=1, alpha=0.5)
                
                # Box
                box = FancyBboxPatch((x-0.6, 4), 1.2, 0.4, boxstyle="round,pad=0.05",
                                   edgecolor=self.COLORS['warning'],
                                   facecolor=self.COLORS['warning'],
                                   linewidth=1, alpha=0.7)
                ax.add_patch(box)
                ax.text(x, 4.2, step.strip()[:12], ha='center', va='center',
                       fontsize=7, fontweight='bold', color='white')
        
        plt.tight_layout()
        output_path = self.output_dir / filename
        plt.savefig(output_path, bbox_inches='tight', dpi=150, facecolor='white')
        plt.close()
        
        return str(output_path)
    
    def _generate_comparison_smart(self, description: str, structure: Dict, 
                                  filename: str) -> Optional[str]:
        """Generate comparison diagram."""
        items = structure['steps'][:4]  # Max 4 items to compare
        
        if not items:
            items = ["Option A", "Option B", "Option C"]
        
        fig, ax = plt.subplots(figsize=(10, 6), dpi=150)
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 6)
        ax.axis('off')
        
        ax.text(5, 5.7, "Comparative Analysis", ha='center', fontsize=12, 
               fontweight='bold', color=self.COLORS['primary'])
        
        # Draw comparison boxes
        box_width = 7.5 / len(items)
        start_x = 1
        colors = [self.COLORS['accent'], self.COLORS['success'], 
                 self.COLORS['warning'], self.COLORS['secondary']]
        
        for i, item in enumerate(items):
            x = start_x + i * box_width
            
            # Main comparison box
            box = FancyBboxPatch((x, 2), box_width-0.2, 2.5, boxstyle="round,pad=0.1",
                               edgecolor=self.COLORS['primary'],
                               facecolor=colors[i % len(colors)],
                               linewidth=2, alpha=0.85)
            ax.add_patch(box)
            
            # Title
            ax.text(x + box_width/2 - 0.1, 4.2, item.strip()[:20], ha='center', 
                   fontsize=9, fontweight='bold', color='white')
            
            # Generic attributes (could be enhanced)
            ax.text(x + box_width/2 - 0.1, 3.6, "●●●", ha='center', fontsize=14, color='white')
            ax.text(x + box_width/2 - 0.1, 2.5, "Features", ha='center', 
                   fontsize=7, color='white', style='italic')
        
        plt.tight_layout()
        output_path = self.output_dir / filename
        plt.savefig(output_path, bbox_inches='tight', dpi=150, facecolor='white')
        plt.close()
        
        return str(output_path)
    
    def _generate_framework_smart(self, description: str, structure: Dict, 
                                 filename: str) -> Optional[str]:
        """Generate research/conceptual framework."""
        components = structure['steps'][:5]
        
        if not components:
            keywords = self._extract_keywords(description)
            components = keywords[:4] if keywords else ["Input", "Processing", "Output"]
        
        fig, ax = plt.subplots(figsize=(10, 6), dpi=150)
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 6)
        ax.axis('off')
        
        # Is this research-related?
        is_academic = any(w.lower() in description.lower() 
                         for w in ['research', 'academic', 'theory', 'framework', 'model', 'analysis'])
        
        title = "Research Framework" if is_academic else "Process Framework"
        ax.text(5, 5.5, title, ha='center', fontsize=12, fontweight='bold', 
               color=self.COLORS['primary'])
        
        # Central component
        if components:
            center_box = FancyBboxPatch((3.5, 3.5), 3, 0.8, boxstyle="round,pad=0.1",
                                      edgecolor=self.COLORS['primary'],
                                      facecolor=self.COLORS['accent'],
                                      linewidth=2.5, alpha=0.9)
            ax.add_patch(center_box)
            ax.text(5, 3.9, components[0].strip()[:25], ha='center', va='center',
                   fontsize=10, fontweight='bold', color='white')
        
        # Surrounding components
        surrounding = components[1:min(5, len(components))]
        positions = [
            (1.5, 4.5), (8.5, 4.5),  # Top left/right
            (1.5, 1.5), (8.5, 1.5),  # Bottom left/right
        ]
        
        for i, (step, (x, y)) in enumerate(zip(surrounding, positions[:len(surrounding)])):
            # Connection line
            if x < 5:  # Left side
                ax.plot([3.5, x+1.2], [3.9, y], 'k-', linewidth=1.5, alpha=0.4)
            else:  # Right side
                ax.plot([6.5, x-1.2], [3.9, y], 'k-', linewidth=1.5, alpha=0.4)
            
            # Component box
            box = FancyBboxPatch((x-0.9, y-0.3), 1.8, 0.6, boxstyle="round,pad=0.05",
                               edgecolor=self.COLORS['secondary'],
                               facecolor=self.COLORS['success'],
                               linewidth=1.5, alpha=0.8)
            ax.add_patch(box)
            ax.text(x, y, step.strip()[:18], ha='center', va='center',
                   fontsize=8, fontweight='bold', color='white')
        
        plt.tight_layout()
        output_path = self.output_dir / filename
        plt.savefig(output_path, bbox_inches='tight', dpi=150, facecolor='white')
        plt.close()
        
        return str(output_path)
