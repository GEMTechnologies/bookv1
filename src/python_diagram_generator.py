"""
Professional Python Diagram Generator
======================================

Generates clean, professional diagrams using matplotlib and graphviz.
No weird AI-generated images - pure code-based, clean visual design.
"""

import os
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle
import numpy as np
from typing import List, Dict, Optional, Tuple
from pathlib import Path
import io
import base64

# Set professional style
plt.style.use('seaborn-v0_8-darkgrid')


class PythonDiagramGenerator:
    """Generate professional diagrams using matplotlib."""
    
    COLORS = {
        'primary': '#1a365d',      # Dark blue
        'secondary': '#2c5282',    # Medium blue
        'accent': '#3182ce',       # Light blue
        'success': '#38a169',      # Green
        'warning': '#d69e2e',      # Orange
        'danger': '#e53e3e',       # Red
        'neutral': '#718096',      # Gray
    }
    
    def __init__(self, output_dir: str = "generated_diagrams"):
        """Initialize diagram generator."""
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
    
    def generate_flowchart(self, steps: List[str], filename: str = "flowchart.png") -> str:
        """
        Generate a clean flowchart diagram.
        
        Args:
            steps: List of process steps
            filename: Output filename
        
        Returns:
            Path to generated diagram
        """
        fig, ax = plt.subplots(figsize=(10, max(4, len(steps) * 1.2)), dpi=150)
        ax.set_xlim(0, 10)
        ax.set_ylim(0, len(steps) * 1.5)
        ax.axis('off')
        
        y_pos = len(steps) * 1.5 - 1
        
        for i, step in enumerate(steps):
            # Box
            box = FancyBboxPatch(
                (1, y_pos - 0.4), 8, 0.8,
                boxstyle="round,pad=0.1",
                edgecolor=self.COLORS['primary'],
                facecolor=self.COLORS['accent'],
                linewidth=2,
                alpha=0.8
            )
            ax.add_patch(box)
            
            # Text
            ax.text(5, y_pos, f"{i+1}. {step}", 
                   ha='center', va='center',
                   fontsize=11, fontweight='bold',
                   color='white')
            
            # Arrow to next step
            if i < len(steps) - 1:
                arrow = FancyArrowPatch(
                    (5, y_pos - 0.5), (5, y_pos - 1),
                    arrowstyle='->', mutation_scale=25,
                    color=self.COLORS['primary'],
                    linewidth=2
                )
                ax.add_patch(arrow)
            
            y_pos -= 1.5
        
        plt.tight_layout()
        output_path = self.output_dir / filename
        plt.savefig(output_path, bbox_inches='tight', dpi=150, facecolor='white')
        plt.close()
        
        return str(output_path)
    
    def generate_cycle_diagram(self, stages: List[str], filename: str = "cycle.png") -> str:
        """
        Generate a clean cycle/circular process diagram.
        
        Args:
            stages: List of cycle stages
            filename: Output filename
        
        Returns:
            Path to generated diagram
        """
        fig, ax = plt.subplots(figsize=(8, 8), dpi=150)
        ax.set_xlim(-2, 2)
        ax.set_ylim(-2, 2)
        ax.set_aspect('equal')
        ax.axis('off')
        
        n_stages = len(stages)
        angles = np.linspace(0, 2 * np.pi, n_stages, endpoint=False)
        radius = 1.3
        
        for i, (angle, stage) in enumerate(zip(angles, stages)):
            # Position
            x = radius * np.cos(angle)
            y = radius * np.sin(angle)
            
            # Circle for stage
            circle = Circle((x, y), 0.4, 
                          edgecolor=self.COLORS['primary'],
                          facecolor=self.COLORS['accent'],
                          linewidth=2,
                          alpha=0.8)
            ax.add_patch(circle)
            
            # Text
            ax.text(x, y, f"{i+1}", 
                   ha='center', va='center',
                   fontsize=12, fontweight='bold',
                   color='white')
            
            # Stage label
            label_angle = angle if angle < np.pi else angle + np.pi
            label_x = (radius + 0.7) * np.cos(angle)
            label_y = (radius + 0.7) * np.sin(angle)
            ax.text(label_x, label_y, stage,
                   ha='center', va='center',
                   fontsize=9, style='italic',
                   bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
            
            # Arrow to next stage
            next_angle = angles[(i + 1) % n_stages]
            next_x = radius * np.cos(next_angle)
            next_y = radius * np.sin(next_angle)
            
            arrow = FancyArrowPatch(
                (x * 0.85, y * 0.85), (next_x * 0.85, next_y * 0.85),
                arrowstyle='->', mutation_scale=20,
                color=self.COLORS['primary'],
                linewidth=2,
                connectionstyle="arc3,rad=0.3"
            )
            ax.add_patch(arrow)
        
        plt.tight_layout()
        output_path = self.output_dir / filename
        plt.savefig(output_path, bbox_inches='tight', dpi=150, facecolor='white')
        plt.close()
        
        return str(output_path)
    
    def generate_hierarchy_diagram(self, data: Dict, filename: str = "hierarchy.png") -> str:
        """
        Generate a hierarchical/tree diagram.
        
        Args:
            data: Dict with 'root', 'level1', 'level2' etc.
            filename: Output filename
        
        Returns:
            Path to generated diagram
        """
        fig, ax = plt.subplots(figsize=(12, 8), dpi=150)
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 10)
        ax.axis('off')
        
        # Root
        root_box = FancyBboxPatch(
            (3.5, 8.5), 3, 0.8,
            boxstyle="round,pad=0.1",
            edgecolor=self.COLORS['primary'],
            facecolor=self.COLORS['primary'],
            linewidth=2
        )
        ax.add_patch(root_box)
        ax.text(5, 8.9, data.get('root', 'Root'), 
               ha='center', va='center',
               fontsize=11, fontweight='bold',
               color='white')
        
        # Level 1
        level1 = data.get('level1', [])
        spacing = 8 / (len(level1) + 1)
        
        for i, item in enumerate(level1):
            x = spacing * (i + 1)
            
            # Box
            box = FancyBboxPatch(
                (x - 1, 6.5), 2, 0.8,
                boxstyle="round,pad=0.05",
                edgecolor=self.COLORS['secondary'],
                facecolor=self.COLORS['accent'],
                linewidth=1.5,
                alpha=0.8
            )
            ax.add_patch(box)
            
            # Text
            ax.text(x, 6.9, item, 
                   ha='center', va='center',
                   fontsize=9, fontweight='bold',
                   color='white')
            
            # Connection line
            ax.plot([5, x], [8.5, 7.3], color=self.COLORS['neutral'], linewidth=1)
        
        plt.tight_layout()
        output_path = self.output_dir / filename
        plt.savefig(output_path, bbox_inches='tight', dpi=150, facecolor='white')
        plt.close()
        
        return str(output_path)
    
    def generate_comparison_matrix(self, 
                                  items: List[str], 
                                  criteria: List[str],
                                  scores: List[List[int]],
                                  filename: str = "comparison.png") -> str:
        """
        Generate a comparison matrix visualization.
        
        Args:
            items: List of items to compare
            criteria: List of comparison criteria
            scores: 2D list of scores (0-5)
            filename: Output filename
        
        Returns:
            Path to generated diagram
        """
        fig, ax = plt.subplots(figsize=(10, 6), dpi=150)
        
        # Create heatmap
        im = ax.imshow(scores, cmap='RdYlGn', aspect='auto', vmin=0, vmax=5)
        
        # Set ticks and labels
        ax.set_xticks(np.arange(len(criteria)))
        ax.set_yticks(np.arange(len(items)))
        ax.set_xticklabels(criteria, fontsize=10)
        ax.set_yticklabels(items, fontsize=10)
        
        # Rotate labels
        plt.setp(ax.get_xticklabels(), rotation=45, ha="right", rotation_mode="anchor")
        
        # Add text annotations
        for i in range(len(items)):
            for j in range(len(criteria)):
                text = ax.text(j, i, scores[i][j],
                             ha="center", va="center", color="black",
                             fontweight='bold', fontsize=11)
        
        ax.set_title("Comparison Matrix", fontsize=14, fontweight='bold', pad=20)
        
        # Colorbar
        cbar = plt.colorbar(im, ax=ax)
        cbar.set_label('Score', rotation=270, labelpad=20)
        
        plt.tight_layout()
        output_path = self.output_dir / filename
        plt.savefig(output_path, bbox_inches='tight', dpi=150, facecolor='white')
        plt.close()
        
        return str(output_path)
    
    def generate_timeline(self, events: List[Tuple[str, str]], 
                         filename: str = "timeline.png") -> str:
        """
        Generate a timeline visualization.
        
        Args:
            events: List of (year/date, event) tuples
            filename: Output filename
        
        Returns:
            Path to generated diagram
        """
        fig, ax = plt.subplots(figsize=(12, 4), dpi=150)
        ax.set_xlim(-1, len(events))
        ax.set_ylim(-0.5, 2)
        ax.axis('off')
        
        for i, (date, event) in enumerate(events):
            # Timeline point
            circle = Circle((i, 1), 0.15,
                          edgecolor=self.COLORS['primary'],
                          facecolor=self.COLORS['accent'],
                          linewidth=2,
                          alpha=0.8)
            ax.add_patch(circle)
            
            # Date label
            ax.text(i, 0.3, date,
                   ha='center', va='top',
                   fontsize=9, fontweight='bold')
            
            # Event label
            ax.text(i, 1.5, event,
                   ha='center', va='bottom',
                   fontsize=9, style='italic',
                   bbox=dict(boxstyle='round', facecolor='lightblue', alpha=0.7))
            
            # Connection line
            if i < len(events) - 1:
                ax.plot([i + 0.15, i + 0.85], [1, 1],
                       color=self.COLORS['neutral'], linewidth=2)
        
        plt.tight_layout()
        output_path = self.output_dir / filename
        plt.savefig(output_path, bbox_inches='tight', dpi=150, facecolor='white')
        plt.close()
        
        return str(output_path)
    
    def generate_pie_chart(self, labels: List[str], sizes: List[float],
                          filename: str = "pie.png") -> str:
        """
        Generate a clean pie chart.
        
        Args:
            labels: Category labels
            sizes: Category sizes
            filename: Output filename
        
        Returns:
            Path to generated diagram
        """
        fig, ax = plt.subplots(figsize=(8, 8), dpi=150)
        
        colors = [self.COLORS['primary'], self.COLORS['secondary'], 
                 self.COLORS['accent'], self.COLORS['success'],
                 self.COLORS['warning'], self.COLORS['danger']]
        colors = colors[:len(labels)]
        
        wedges, texts, autotexts = ax.pie(
            sizes, labels=labels, autopct='%1.1f%%',
            colors=colors, startangle=90,
            textprops={'fontsize': 10, 'fontweight': 'bold'}
        )
        
        # Style text
        for autotext in autotexts:
            autotext.set_color('white')
            autotext.set_fontweight('bold')
        
        ax.set_title("Distribution", fontsize=14, fontweight='bold', pad=20)
        plt.tight_layout()
        
        output_path = self.output_dir / filename
        plt.savefig(output_path, bbox_inches='tight', dpi=150, facecolor='white')
        plt.close()
        
        return str(output_path)
    
    def generate_bar_chart(self, categories: List[str], values: List[float],
                          filename: str = "bars.png") -> str:
        """
        Generate a clean bar chart.
        
        Args:
            categories: Category labels
            values: Values for each category
            filename: Output filename
        
        Returns:
            Path to generated diagram
        """
        fig, ax = plt.subplots(figsize=(10, 6), dpi=150)
        
        x_pos = np.arange(len(categories))
        bars = ax.bar(x_pos, values, 
                     color=self.COLORS['accent'],
                     edgecolor=self.COLORS['primary'],
                     linewidth=2,
                     alpha=0.8)
        
        # Add value labels on bars
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{height:.1f}',
                   ha='center', va='bottom',
                   fontweight='bold', fontsize=10)
        
        ax.set_xlabel('Categories', fontsize=11, fontweight='bold')
        ax.set_ylabel('Values', fontsize=11, fontweight='bold')
        ax.set_title('Bar Chart', fontsize=14, fontweight='bold')
        ax.set_xticks(x_pos)
        ax.set_xticklabels(categories, fontsize=10)
        ax.grid(axis='y', alpha=0.3)
        
        plt.tight_layout()
        output_path = self.output_dir / filename
        plt.savefig(output_path, bbox_inches='tight', dpi=150, facecolor='white')
        plt.close()
        
        return str(output_path)


# Convenience functions
def generate_flowchart(steps: List[str]) -> str:
    """Quick flowchart generation."""
    generator = PythonDiagramGenerator()
    return generator.generate_flowchart(steps)


def generate_cycle(stages: List[str]) -> str:
    """Quick cycle diagram generation."""
    generator = PythonDiagramGenerator()
    return generator.generate_cycle_diagram(stages)


def generate_hierarchy(data: Dict) -> str:
    """Quick hierarchy diagram generation."""
    generator = PythonDiagramGenerator()
    return generator.generate_hierarchy_diagram(data)


def generate_comparison(items: List[str], criteria: List[str], scores: List[List[int]]) -> str:
    """Quick comparison matrix generation."""
    generator = PythonDiagramGenerator()
    return generator.generate_comparison_matrix(items, criteria, scores)


def generate_timeline(events: List[Tuple[str, str]]) -> str:
    """Quick timeline generation."""
    generator = PythonDiagramGenerator()
    return generator.generate_timeline(events)
