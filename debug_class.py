
try:
    from src.intelligent_book_formatter import IntelligentMarkdownConverter
    print("Class imported successfully")
    
    if hasattr(IntelligentMarkdownConverter, '_generate_css_diagram'):
        print("✅ _generate_css_diagram exists in class")
    else:
        print("❌ _generate_css_diagram MISSING from class")
        print("Attributes:", dir(IntelligentMarkdownConverter))
        
    instance = IntelligentMarkdownConverter()
    if hasattr(instance, '_generate_css_diagram'):
        print("✅ _generate_css_diagram exists in instance")
    else:
        print("❌ _generate_css_diagram MISSING from instance")

except Exception as e:
    print(f"Error: {e}")
