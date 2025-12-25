"""
Clean Diagram Service
=====================

Uses Python matplotlib and SVG for clean, professional diagrams.
No weird AI-generated images.
"""

from typing import Optional, List, Dict, Tuple
from enum import Enum
import os
import hashlib
from pathlib import Path


class DiagramType(Enum):
    """Types of diagrams we can generate."""
    FLOWCHART = "flowchart"
    PROCESS = "process"
    FRAMEWORK = "framework"
    CONCEPT_MAP = "concept_map"
    COMPARISON = "comparison"
    TIMELINE = "timeline"
    HIERARCHY = "hierarchy"
    CYCLE = "cycle"
    METHODOLOGY = "methodology"


class CleanDiagramService:
    """
    Service for generating clean, professional diagrams.
    Uses matplotlib for python diagrams and SVG for vector graphics.
    """
    
    def __init__(self, output_dir: str = "generated_diagrams"):
        """Initialize the diagram service."""
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        # Initialize generators
        self._init_generators()
    
    def _init_generators(self):
        """Initialize diagram generators."""
        # Try different import paths for flexibility
        
        # 1. PlantUML Generator (HIGHEST PRIORITY - free, supports complex diagrams)
        try:
            try:
                from books.src.plantuml_generator import PlantUMLGenerator
                plantuml_gen_class = PlantUMLGenerator
            except ImportError:
                from src.plantuml_generator import PlantUMLGenerator
                plantuml_gen_class = PlantUMLGenerator
            
            self.plantuml_gen = plantuml_gen_class(str(self.output_dir / "plantuml"))
            print("   ✅ PlantUML generator initialized (FREE, supports complex diagrams)")
        except Exception as e:
            print(f"   ⚠️ PlantUML not available: {e}")
            self.plantuml_gen = None
        
        # 2. Initialize ASCIDiagramGenerator (SECONDARY - clean, professional ASCII)
        try:
            try:
                from books.src.ascii_diagram_generator import ASCIIDiagramGenerator
                ascii_gen_class = ASCIIDiagramGenerator
            except ImportError:
                from src.ascii_diagram_generator import ASCIIDiagramGenerator
                ascii_gen_class = ASCIIDiagramGenerator
            
            self.ascii_gen = ascii_gen_class(str(self.output_dir / "ascii"))
        except Exception as e:
            print(f"   ⚠️ Failed to initialize ASCIIDiagramGenerator: {e}")
            self.ascii_gen = None
        

        # Fallback: SmartDiagramGenerator (second priority)
        try:
            try:
                from books.src.smart_diagram_generator import SmartDiagramGenerator
                smart_gen_class = SmartDiagramGenerator
            except ImportError:
                from src.smart_diagram_generator import SmartDiagramGenerator
                smart_gen_class = SmartDiagramGenerator
            
            self.smart_gen = smart_gen_class(str(self.output_dir / "smart"))
        except Exception as e:
            print(f"   ⚠️ Failed to initialize SmartDiagramGenerator: {e}")
            self.smart_gen = None
        
        # Fallback to Python generator
        python_gen_class = None
        
        try:
            try:
                from books.src.python_diagram_generator import PythonDiagramGenerator
                python_gen_class = PythonDiagramGenerator
            except ImportError:
                from src.python_diagram_generator import PythonDiagramGenerator
                python_gen_class = PythonDiagramGenerator
            
            self.python_gen = python_gen_class(str(self.output_dir / "python"))
        except Exception as e:
            print(f"   ⚠️ Failed to initialize PythonDiagramGenerator: {e}")
            self.python_gen = None
        
        # Try importing SVGDiagramGenerator
        try:
            try:
                from books.src.svg_diagram_generator import SVGDiagramGenerator
                svg_gen_class = SVGDiagramGenerator
            except ImportError:
                from src.svg_diagram_generator import SVGDiagramGenerator
                svg_gen_class = SVGDiagramGenerator
            
            self.svg_gen = svg_gen_class(str(self.output_dir / "svg"))
        except Exception as e:
            print(f"   ⚠️ Failed to initialize SVGDiagramGenerator: {e}")
            self.svg_gen = None
    
    def create_diagram(self, description: str, diagram_type: DiagramType, 
                      save: bool = True) -> Optional[str]:
        """
        Create a diagram based on description and type.
        
        Args:
            description: Description of what the diagram should show
            diagram_type: Type of diagram to create
            save: Whether to save the diagram
        
        Returns:
            Path to generated diagram, or None on failure
        """
        try:
            if diagram_type == DiagramType.FLOWCHART:
                return self._create_flowchart(description)
            elif diagram_type == DiagramType.PROCESS:
                return self._create_process(description)
            elif diagram_type == DiagramType.FRAMEWORK:
                return self._create_framework(description)
            elif diagram_type == DiagramType.CONCEPT_MAP:
                return self._create_concept_map(description)
            elif diagram_type == DiagramType.COMPARISON:
                return self._create_comparison(description)
            elif diagram_type == DiagramType.TIMELINE:
                return self._create_timeline(description)
            elif diagram_type == DiagramType.CYCLE:
                return self._create_cycle(description)
            elif diagram_type == DiagramType.METHODOLOGY:
                return self._create_methodology(description)
            else:
                return self._create_framework(description)  # Default
        except Exception as e:
            print(f"      ⚠️ Diagram creation failed: {e}")
            return None
        
    def _get_content_hash(self, description: str) -> str:
        """Generate a stable MD5 hash from description."""
        return hashlib.md5(description.encode()).hexdigest()[:8]

    def _create_flowchart(self, description: str) -> Optional[str]:
        """Create a flowchart from description using ASCII art."""
        # Use ASCII generator first (clean, professional, controlled)
        if self.ascii_gen:
            filename = f"flowchart_{self._get_content_hash(description)}.png"
            result = self.ascii_gen.generate_from_ascii(description, filename)
            if result:
                return result
        
        # Fallback to smart generator
        if self.smart_gen:
            filename = f"flowchart_{self._get_content_hash(description)}.png"
            result = self.smart_gen.generate_smart_diagram(description, 'flowchart', filename)
            if result:
                return str(self.output_dir / "smart" / filename)
        
        # Final fallback to basic Python generator
        steps = self._parse_steps(description)
        if not steps:
            steps = ["Start", description[:30], "End"]
        
        if self.python_gen:
            filename = f"flowchart_{self._get_content_hash(description)}.png"
            result = self.python_gen.generate_flowchart(steps, filename)
            if result:
                return str(self.output_dir / "python" / filename)
        
        return None
    
    def _create_process(self, description: str) -> Optional[str]:
        """Create a process diagram using ASCII art."""
        if self.ascii_gen:
            filename = f"process_{self._get_content_hash(description)}.png"
            result = self.ascii_gen.generate_from_ascii(description, filename)
            if result:
                return result
        
        # Fallback to smart generator
        if self.smart_gen:
            filename = f"process_{self._get_content_hash(description)}.png"
            result = self.smart_gen.generate_smart_diagram(description, 'process', filename)
            if result:
                return str(self.output_dir / "smart" / filename)
        
        # Final fallback
        steps = self._parse_steps(description)
        if not steps:
            steps = ["Initiate", "Execute", "Evaluate", "Complete"]
        
        if self.python_gen:
            filename = f"process_{self._get_content_hash(description)}.png"
            result = self.python_gen.generate_flowchart(steps, filename)
            if result:
                return str(self.output_dir / "python" / filename)
        
        return None
    
    def _create_framework(self, description: str) -> Optional[str]:
        """Create a framework diagram using ASCII art."""
        if self.ascii_gen:
            filename = f"framework_{self._get_content_hash(description)}.png"
            result = self.ascii_gen.generate_from_ascii(description, filename)
            if result:
                return result
        
        # Fallback to smart generator
        if self.smart_gen:
            filename = f"framework_{self._get_content_hash(description)}.png"
            result = self.smart_gen.generate_smart_diagram(description, 'framework', filename)
            if result:
                return str(self.output_dir / "smart" / filename)
        
        # Final fallback
        components = self._extract_components(description, 4)
        if not components:
            components = ["Input", "Process", "Output", "Feedback"]
        
        if self.svg_gen:
            filename = f"framework_{self._get_content_hash(description)}.svg"
            result = self.svg_gen.generate_research_framework(
                "Research Framework", components, filename
            )
            if result:
                return str(self.output_dir / "svg" / filename)
        
        return None
    
    def _create_concept_map(self, description: str) -> Optional[str]:
        """Create a concept map using ASCII art."""
        if self.ascii_gen:
            filename = f"concept_map_{self._get_content_hash(description)}.png"
            result = self.ascii_gen.generate_from_ascii(description, filename)
            if result:
                return result
        
        # Fallback to smart generator
        if self.smart_gen:
            filename = f"concept_map_{self._get_content_hash(description)}.png"
            result = self.smart_gen.generate_smart_diagram(description, 'framework', filename)
            if result:
                return str(self.output_dir / "smart" / filename)
        
        # Final fallback
        lines = description.split('\n')
        central = lines[0] if lines else "Central Concept"
        
        concepts = self._extract_components(description, 6)
        if not concepts:
            concepts = ["Concept 1", "Concept 2", "Concept 3", "Concept 4"]
        
        if self.svg_gen:
            filename = f"concept_map_{self._get_content_hash(description)}.svg"
            result = self.svg_gen.generate_concept_map(central, concepts, filename)
            if result:
                return str(self.output_dir / "svg" / filename)
        
        return None
    
    def _create_comparison(self, description: str) -> Optional[str]:
        """Create a comparison diagram using ASCII art."""
        if self.ascii_gen:
            filename = f"comparison_{self._get_content_hash(description)}.png"
            result = self.ascii_gen.generate_from_ascii(description, filename)
            if result:
                return result
        
        # Fallback to smart generator
        if self.smart_gen:
            filename = f"comparison_{self._get_content_hash(description)}.png"
            result = self.smart_gen.generate_smart_diagram(description, 'comparison', filename)
            if result:
                return str(self.output_dir / "smart" / filename)
        
        # Final fallback
        if self.python_gen:
            items = ["Item A", "Item B", "Item C"]
            criteria = ["Criteria 1", "Criteria 2", "Criteria 3"]
            scores = [[3, 4, 2], [4, 3, 4], [5, 2, 3]]
            
            filename = f"comparison_{self._get_content_hash(description)}.png"
            result = self.python_gen.generate_comparison_matrix(
                items, criteria, scores, filename
            )
            if result:
                return str(self.output_dir / "python" / filename)
        
        return None
    
    def _create_timeline(self, description: str) -> Optional[str]:
        """Create a timeline diagram using ASCII art."""
        if self.ascii_gen:
            filename = f"timeline_{self._get_content_hash(description)}.png"
            result = self.ascii_gen.generate_from_ascii(description, filename)
            if result:
                return result
        
        # Fallback to smart generator
        if self.smart_gen:
            filename = f"timeline_{self._get_content_hash(description)}.png"
            result = self.smart_gen.generate_smart_diagram(description, 'timeline', filename)
            if result:
                return str(self.output_dir / "smart" / filename)
        
        # Final fallback
        events = [
            ("2020", "Start"),
            ("2021", "Develop"),
            ("2022", "Implement"),
            ("2023", "Review"),
            ("2024", "Conclude")
        ]
        
        if self.python_gen:
            filename = f"timeline_{self._get_content_hash(description)}.png"
            result = self.python_gen.generate_timeline(events, filename)
            if result:
                return str(self.output_dir / "python" / filename)
        
        return None
    
    def _create_cycle(self, description: str) -> Optional[str]:
        """Create a cycle/circular diagram using ASCII art."""
        if self.ascii_gen:
            filename = f"cycle_{self._get_content_hash(description)}.png"
            result = self.ascii_gen.generate_from_ascii(description, filename)
            if result:
                return result
        
        # Fallback to smart generator
        if self.smart_gen:
            filename = f"cycle_{self._get_content_hash(description)}.png"
            result = self.smart_gen.generate_smart_diagram(description, 'cycle', filename)
            if result:
                return str(self.output_dir / "smart" / filename)
        
        # Final fallback
        stages = self._parse_steps(description)
        if not stages:
            stages = ["Plan", "Execute", "Review", "Improve"]
        
        if self.python_gen:
            filename = f"cycle_{self._get_content_hash(description)}.png"
            result = self.python_gen.generate_cycle_diagram(stages, filename)
            if result:
                return str(self.output_dir / "python" / filename)
        
        return None
    
    def _create_methodology(self, description: str) -> Optional[str]:
        """Create a methodology diagram using ASCII art."""
        if self.ascii_gen:
            filename = f"methodology_{hash(description) % 10000}.png"
            result = self.ascii_gen.generate_from_ascii(description, filename)
            if result:
                return result
        
        # Fallback to smart generator
        if self.smart_gen:
            filename = f"methodology_{hash(description) % 10000}.png"
            result = self.smart_gen.generate_smart_diagram(description, 'flowchart', filename)
            if result:
                return str(self.output_dir / "smart" / filename)
        
        # Final fallback
        phases = [
            ("Phase 1", "Analysis"),
            ("Phase 2", "Design"),
            ("Phase 3", "Build"),
            ("Phase 4", "Test"),
            ("Phase 5", "Deploy")
        ]
        
        if self.svg_gen:
            filename = "methodology.svg"
            result = self.svg_gen.generate_methodology_diagram(
                "Research Methodology", phases, filename
            )
            if result:
                return str(self.output_dir / "svg" / filename)
        
        return None
    
    def _parse_steps(self, text: str, max_steps: int = 6) -> List[str]:
        """Parse steps from text."""
        # Look for numbered lists or bullet points
        lines = text.split('\n')
        steps = []
        
        for line in lines:
            line = line.strip()
            # Remove bullets, numbers, hyphens
            for prefix in ['- ', '* ', '• ', '1. ', '2. ', '3. ', '4. ', '5. ', '6. ']:
                if line.startswith(prefix):
                    line = line[len(prefix):]
            
            if line and len(steps) < max_steps:
                steps.append(line)
        
        return steps[:max_steps]
    
    def _extract_components(self, text: str, count: int = 4) -> List[str]:
        """Extract components/concepts from text."""
        # Simple extraction - could be enhanced
        components = []
        lines = text.split('\n')
        
        for line in lines:
            line = line.strip()
            if line and len(components) < count:
                # Clean up the line
                for char in [':', '-', '*', '•']:
                    line = line.replace(char, '')
                line = line.strip()
                if len(line) > 3:
                    components.append(line)
        
        return components[:count]


# Convenience functions
def create_clean_diagram(description: str, diagram_type: str = "framework") -> Optional[str]:
    """
    Quick diagram creation.
    
    Args:
        description: What the diagram should show
        diagram_type: Type of diagram (flowchart, framework, concept_map, etc.)
    
    Returns:
        Path to generated diagram
    """
    try:
        dtype = DiagramType[diagram_type.upper()]
    except KeyError:
        dtype = DiagramType.FRAMEWORK
    
    service = CleanDiagramService()
    return service.create_diagram(description, dtype)


def create_flowchart(steps: List[str]) -> Optional[str]:
    """Create a flowchart."""
    service = CleanDiagramService()
    return service._create_flowchart("\n".join(steps))


def create_framework(components: List[str]) -> Optional[str]:
    """Create a framework diagram."""
    service = CleanDiagramService()
    return service._create_framework("\n".join(components))


def create_concept_map(central: str, concepts: List[str]) -> Optional[str]:
    """Create a concept map."""
    service = CleanDiagramService()
    description = f"{central}\n" + "\n".join(concepts)
    return service._create_concept_map(description)
