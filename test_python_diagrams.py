from src.ascii_diagram_generator import ASCIIDiagramGenerator
import os

def test_python_diagrams():
    generator = ASCIIDiagramGenerator(output_dir="test_output/python_diagrams")
    
    descriptions = [
        "A timeline showing the evolution of security from 2000 to 2025",
        "A hierarchy pyramid of military command: General, Colonel, Captain, Lieutenant",
        "A SWOT matrix analysis of South Sudan's economic potential",
        "A cycle of iterative development: Plan, Build, Test, Deploy",
        "A conceptual flow of inputs and outputs in a government system"
    ]
    
    for i, desc in enumerate(descriptions):
        path = generator.generate_from_ascii(desc, f"test_{i}.png")
        print(f"✅ Generated Python Diagram {i+1}: {path}")

if __name__ == "__main__":
    test_python_diagrams()
