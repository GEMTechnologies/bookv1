"""
PlantUML Diagram Generator
==========================

Free, local diagram generation using PlantUML.
Perfect for complex diagrams with cycles, feedback loops, and labeled connections.

Now with INTELLIGENT auto-variation of colors and diagram types!
"""

import subprocess
import hashlib
import os
from pathlib import Path
from typing import Optional, List
import tempfile

# Import intelligent generator for auto-varying designs
try:
    from src.intelligent_plantuml import IntelligentPlantUMLGenerator
    INTELLIGENT_AVAILABLE = True
except ImportError:
    INTELLIGENT_AVAILABLE = False



class PlantUMLGenerator:
    """Generate diagrams using PlantUML (free, no API costs)."""
    
    def __init__(self, output_dir: str = "generated_diagrams/plantuml", plantuml_jar: str = None):
        """Initialize PlantUML generator.
        
        Args:
            output_dir: Directory to save generated diagrams
            plantuml_jar: Path to plantuml.jar file (defaults to ./plantuml.jar)
        """
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        # Find PlantUML JAR
        if plantuml_jar:
            self.plantuml_jar = Path(plantuml_jar)
        else:
            # Try common locations
            possible_paths = [
                Path("plantuml.jar"),
                Path("/usr/share/plantuml/plantuml.jar"),
                Path.home() / "plantuml.jar"
            ]
            self.plantuml_jar = None
            for path in possible_paths:
                if path.exists():
                    self.plantuml_jar = path
                    break
            
            if not self.plantuml_jar:
                raise FileNotFoundError(
                    "PlantUML JAR not found. Please download from "
                    "https://plantuml.com/download and place in current directory."
                )
    
    def _get_content_hash(self, text: str) -> str:
        """Generate MD5 hash for content."""
        return hashlib.md5(text.encode()).hexdigest()[:12]
    
    def generate_from_description(self, description: str, filename: Optional[str] = None) -> Optional[str]:
        """Generate diagram from natural language description.
        
        NOW USES INTELLIGENT AUTO-VARYING SYSTEM for colors and diagram types!
        """
        # Use intelligent generator if available
        if INTELLIGENT_AVAILABLE:
            try:
                intel_gen = IntelligentPlantUMLGenerator()
                plantuml_code = intel_gen.generate_intelligent_plantuml(description)
                return self.generate_from_plantuml(plantuml_code, filename)
            except Exception as e:
                print(f"Intelligent generator failed, using fallback: {e}")
        
        # Fallback to simple conversion
        plantuml_code = self._description_to_plantuml(description)
        return self.generate_from_plantuml(plantuml_code, filename)
    
    def _description_to_plantuml(self, description: str) -> str:
        """Convert natural language description to PlantUML syntax.
        
        This is a basic converter. For complex diagrams, users should
        provide explicit PlantUML syntax.
        """
        lines = description.strip().split('\n')
        
        # Start PlantUML
        puml = ["@startuml"]
        puml.append("skinparam backgroundColor white")
        puml.append("skinparam defaultFontName Arial")
        puml.append("skinparam rectangleFontSize 11")
        puml.append("skinparam rectangleBorderColor #2563eb")
        puml.append("skinparam rectangleBackgroundColor #eff6ff")
        puml.append("")
        
        # Extract components (simple approach)
        components = []
        for line in lines:
            line = line.strip()
            if line and not line.startswith('[') and not line.startswith('('):
                # Replace special characters
                clean = line.replace('(', '\\n(').replace(')', ')')
                components.append(clean)
        
        # Create rectangles
        for i, comp in enumerate(components[:10]):  # Limit to 10
            alias = f"comp{i}"
            puml.append(f'rectangle "{comp}" as {alias}')
        
        # Create simple flow
        if len(components) > 1:
            puml.append("")
            for i in range(len(components) - 1):
                if i < 9:  # Safety check
                    puml.append(f"comp{i} -down-> comp{i+1}")
        
        puml.append("@enduml")
        return '\n'.join(puml)
    
    def generate_from_plantuml(self, plantuml_code: str, filename: Optional[str] = None) -> Optional[str]:
        """Generate diagram from explicit PlantUML syntax.
        
        Args:
            plantuml_code: PlantUML code (with @startuml/@enduml)
            filename: Output filename (optional, auto-generated if not provided)
        
        Returns:
            Path to generated PNG file, or None on failure
        """
        try:
            # Generate filename if not provided
            if not filename:
                content_hash = self._get_content_hash(plantuml_code)
                filename = f"diagram_{content_hash}.png"
            
            # Ensure .png extension
            if not filename.endswith('.png'):
                filename = filename.replace('.', '_') + '.png'
            
            output_path = self.output_dir / filename
            
            # Create temporary file for PlantUML input
            with tempfile.NamedTemporaryFile(mode='w', suffix='.puml', delete=False) as f:
                f.write(plantuml_code)
                temp_puml = f.name
            
            try:
                # Set GRAPHVIZ_DOT environment variable to help PlantUML find dot
                env = os.environ.copy()
                env['GRAPHVIZ_DOT'] = '/usr/bin/dot'  # Standard Linux location
                
                # Run PlantUML
                cmd = [
                    'java', '-jar', str(self.plantuml_jar),
                    '-tpng',  # PNG output
                    '-o', str(self.output_dir.absolute()),
                    temp_puml
                ]
                
                result = subprocess.run(
                    cmd,
                    capture_output=True,
                    text=True,
                    timeout=30,
                    env=env  # Pass environment with GRAPHVIZ_DOT set
                )
                
                if result.returncode != 0:
                    print(f"PlantUML error: {result.stderr}")
                    return None
                
                # PlantUML creates file with same name as input but .png extension
                temp_output = Path(temp_puml).with_suffix('.png')
                generated_file = self.output_dir / temp_output.name
                
                # Rename to desired filename
                if generated_file.exists() and generated_file != output_path:
                    generated_file.rename(output_path)
                
                if output_path.exists():
                    return str(output_path)
                else:
                    print(f"PlantUML output file not found: {output_path}")
                    return None
                    
            finally:
                # Clean up temp file
                if os.path.exists(temp_puml):
                    os.unlink(temp_puml)
                
        except subprocess.TimeoutExpired:
            print("PlantUML generation timed out")
            return None
        except Exception as e:
            print(f"PlantUML generation failed: {e}")
            return None


# Convenience function
def generate_plantuml_diagram(plantuml_code: str, output_file: str = None) -> Optional[str]:
    """Quick PlantUML diagram generation.
    
    Args:
        plantuml_code: PlantUML syntax
        output_file: Optional output filename
    
    Returns:
        Path to generated PNG
    """
    gen = PlantUMLGenerator()
    return gen.generate_from_plantuml(plantuml_code, output_file)
