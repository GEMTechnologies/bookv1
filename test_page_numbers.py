#!/usr/bin/env python3
"""
Test script to verify the new page number styling in PDF generation.
"""

import os
import sys
from src.export_manager import export_to_professional_pdf

def test_page_number_styling():
    print("🧪 Testing Page Number Styling in PDF...")
    print("=" * 60)
    
    # Create test output directory
    test_dir = "test_output_pagenums"
    os.makedirs(test_dir, exist_ok=True)
    
    # Create test markdown sections with enough content to span multiple pages
    print("\n📝 Creating test markdown content...")
    
    section1_content = """## Section 1: Introduction to Testing

This is the first chapter of our test document. We're creating this to verify that the page numbers
appear correctly at the bottom-right corner of each page with a nice semi-circle background.

### Background

Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod tempor incididunt ut labore 
et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut 
aliquip ex ea commodo consequat.

### Methodology

Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. 
Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est 
laborum.

### Key Findings

Sed ut perspiciatis unde omnis iste natus error sit voluptatem accusantium doloremque laudantium, totam 
rem aperiam, eaque ipsa quae ab illo inventore veritatis et quasi architecto beatae vitae dicta sunt 
explicabo.

Nemo enim ipsam voluptatem quia voluptas sit aspernatur aut odit aut fugit, sed quia consequuntur magni 
dolores eos qui ratione voluptatem sequi nesciunt.

### Discussion

At vero eos et accusamus et iusto odio dignissimos ducimus qui blanditiis praesentium voluptatum deleniti 
atque corrupti quos dolores et quas molestias excepturi sint occaecati cupiditate non provident.

## Conclusion

This section demonstrates the page number styling that should appear at the bottom-right of each page
with a nice blue semi-circle background and 18pt bold white text."""

    section2_content = """## Section 2: Advanced Concepts

This chapter continues our exploration with more detailed content to ensure we have multiple pages
in the generated PDF.

### Theoretical Framework

The theoretical framework underpinning this research draws from multiple disciplines including 
sociology, psychology, and political science. Each discipline contributes unique perspectives 
that enrich our understanding of the phenomenon under study.

### Research Design

Our research design employs a mixed-methods approach, combining quantitative surveys with 
qualitative interviews to provide a comprehensive view of the subject matter. This triangulation
of methods enhances the validity and reliability of our findings.

### Data Collection

Data collection was conducted over a period of six months, involving both primary and secondary
sources. Primary data was gathered through structured interviews and surveys, while secondary
data was obtained from academic journals, government reports, and statistical databases.

### Analysis Methodology

The analysis employed both statistical techniques and thematic analysis. Quantitative data was
processed using SPSS and R, while qualitative data was coded and analyzed using NVivo software.

### Ethical Considerations

All research activities were conducted in accordance with ethical guidelines, ensuring participant
confidentiality, informed consent, and the right to withdraw from the study at any time.

### Results and Discussion

The results indicate significant patterns that warrant further investigation. These findings 
contribute to the existing body of knowledge and suggest several directions for future research."""

    section3_content = """## Section 3: Implications and Future Work

This final section discusses the implications of our findings and suggests directions for 
future research.

### Practical Implications

The findings of this research have several practical implications for policy makers and 
practitioners in the field. These insights can inform the development of more effective
strategies and interventions.

### Theoretical Contributions

This work contributes to theoretical development by proposing a new framework that integrates
previously disparate concepts. This framework provides a more comprehensive understanding of
the phenomena under investigation.

### Limitations

Like all research, this study has certain limitations that should be acknowledged. These include
the sample size, geographical constraints, and temporal factors that may affect generalizability.

### Future Research Directions

Future research should address these limitations and explore additional dimensions of the topic.
Specifically, longitudinal studies could provide insights into temporal dynamics, while cross-cultural
comparisons could enhance our understanding of contextual factors.

### Conclusion

In conclusion, this research provides valuable insights into an important area of study. The
findings contribute to both theoretical understanding and practical application, while also
identifying areas for future investigation.

## References

1. Smith, J. (2020). *Research Methods in Social Sciences*. Academic Press.
2. Johnson, M. (2021). *Advanced Statistical Analysis*. Cambridge University Press.
3. Williams, K. (2019). *Qualitative Research Design*. Oxford University Press.

## Appendices

Additional materials and supplementary data are available in the appendices section."""

    # Write test sections
    with open(f"{test_dir}/Section_1_Introduction.md", "w", encoding="utf-8") as f:
        f.write(section1_content)
    
    with open(f"{test_dir}/Section_2_Advanced.md", "w", encoding="utf-8") as f:
        f.write(section2_content)
    
    with open(f"{test_dir}/Section_3_Implications.md", "w", encoding="utf-8") as f:
        f.write(section3_content)
    
    print("✅ Created 3 test sections")
    
    # Generate professional PDF
    print("\n📚 Generating PDF with professional formatting...")
    pdf_path = export_to_professional_pdf(
        output_dir=test_dir,
        title="Page Number Styling Test",
        author="Test Author",
        subtitle="Verification of Enhanced Page Numbers",
        use_images=False,  # Disable images for faster testing
        use_diagrams=False  # Disable diagrams for faster testing
    )
    
    if pdf_path and os.path.exists(pdf_path):
        file_size = os.path.getsize(pdf_path) / 1024
        print("\n" + "=" * 60)
        print("✅ SUCCESS! PDF Generated!")
        print("=" * 60)
        print(f"📄 File: {pdf_path}")
        print(f"📊 Size: {file_size:.1f} KB")
        print("\n🔍 Please verify the following in the PDF:")
        print("   • Page numbers appear at bottom-right corner")
        print("   • Font size is 18pt (larger and bold)")
        print("   • White text on blue background (#3182ce)")
        print("   • Semi-circle shape (rounded top)")
        print("=" * 60)
        return True
    else:
        print("\n❌ FAILED: PDF generation failed")
        print("   Check if WeasyPrint is installed:")
        print("   pip install weasyprint")
        return False

if __name__ == "__main__":
    success = test_page_number_styling()
    sys.exit(0 if success else 1)
