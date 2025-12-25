from src.intelligent_book_formatter import IntelligentMarkdownConverter
import os

def test_diagrams():
    converter = IntelligentMarkdownConverter(output_dir="test_output")
    
    descriptions = [
        "A timeline showing the evolution of security from 2000 to 2025",
        "A hierarchy pyramid of military command: General, Colonel, Captain, Lieutenant",
        "A SWOT matrix analysis of South Sudan's economic potential",
        "A cycle of iterative development: Plan, Build, Test, Deploy",
        "A conceptual flow of inputs and outputs in a government system"
    ]
    
    import src.intelligent_book_formatter as ibf
    html_content = "<html><head><style>" + ibf.BOOK_CSS + "</style></head><body>"
    
    for i, desc in enumerate(descriptions):
        html_content += f"<h3>Test Case {i+1}: {desc}</h3>"
        diagram = converter._generate_css_diagram(desc, f"Figure {i+1}")
        html_content += f'<div style="margin: 20px; border: 1px solid #ccc; padding: 10px;">{diagram}</div>'
    
    html_content += "</body></html>"
    
    os.makedirs("test_output", exist_ok=True)
    with open("test_output/diagram_test.html", "w") as f:
        f.write(html_content)
    
    print("✅ Diagram test page generated: test_output/diagram_test.html")

if __name__ == "__main__":
    test_diagrams()
