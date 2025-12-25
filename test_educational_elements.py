#!/usr/bin/env python3
"""
Test Educational Elements - Verify educational boxes render correctly
"""
import os
import sys

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.intelligent_book_formatter import IntelligentBookFormatter, BookMetadata

def create_test_content():
    """Create sample markdown with all educational element types."""
    return '''
# Research Methodology in South Sudan

## Introduction to Qualitative Research

[OBJECTIVES]
- Understand the difference between qualitative and quantitative research
- Identify appropriate contexts for qualitative methods in South Sudan
- Apply ethical considerations to research design
- Design culturally sensitive data collection instruments
[/OBJECTIVES]

Qualitative research provides rich, contextual understanding of social phenomena. In South Sudan, where cultural diversity and post-conflict dynamics shape every aspect of society, qualitative methods offer unique insights that numbers alone cannot capture.

[KEY TERM: Epistemology - The philosophical study of knowledge, including its nature, sources, and validity. Understanding epistemology helps researchers justify their methodological choices.]

### Cultural Considerations

When conducting research in South Sudan, researchers must navigate complex cultural dynamics. Each of the ten states has distinct traditions, languages, and social structures that influence how people share information and build trust.

[EXAMPLE: In 2018, a health researcher in Warrap State found that traditional healing practices were deeply intertwined with Christian beliefs. By acknowledging this syncretism rather than dismissing it, the researcher gained community trust and collected richer data about healthcare preferences.]

### Ethical Research Practices

Research ethics take on special significance in post-conflict societies like South Sudan, where communities have experienced trauma and may be vulnerable to exploitation.

[REFLECTION: How might power imbalances between foreign researchers and local communities affect the informed consent process? What steps can researchers take to ensure genuine voluntary participation?]

## Data Collection Methods

### Interviews and Focus Groups

Semi-structured interviews allow flexibility while maintaining focus on research objectives. In South Sudanese contexts, this flexibility is crucial for building rapport and allowing participants to share stories in their own way.

[ACTIVITY: Design a 10-question semi-structured interview guide for exploring women's experiences with entrepreneurship in Juba. Consider: 
1. How will you build trust before asking sensitive questions?
2. What language will participants prefer?
3. How will you handle emotional responses?
4. What compensation (if any) is appropriate?]

### Observation and Ethnography

Participant observation requires researchers to immerse themselves in communities, observing and participating in daily activities. This method is particularly valuable for understanding tacit knowledge and unspoken cultural norms.

[THINK: If you were observing decision-making processes in a Dinka cattle camp, what ethical considerations would arise? How might your presence as an observer change the dynamics you're trying to understand?]

## Advanced Research Methods

For students interested in pursuing research careers, advanced methods offer opportunities to make significant contributions to knowledge about South Sudan.

[EXTENSION: Explore mixed-methods approaches that combine qualitative and quantitative data. Design a research project that uses aerial imagery analysis of land use patterns (quantitative) alongside oral history interviews with displaced communities (qualitative). How do these methods complement each other?]

## Chapter Review

[SUMMARY]
This chapter introduced qualitative research methodology with specific attention to South Sudanese contexts. We explored the philosophical foundations of qualitative research, examined various data collection methods including interviews, focus groups, and ethnography, and emphasized the critical importance of cultural sensitivity and research ethics.

Key takeaways:
- Qualitative research provides depth and context that quantitative methods cannot capture
- Cultural awareness is essential for ethical and effective research in South Sudan
- Multiple data collection methods can be combined to triangulate findings
- Researcher reflexivity helps acknowledge and mitigate bias

Remember that research is not a neutral act—it involves relationships, power dynamics, and responsibilities to the communities we study.
[SUMMARY]

---

## Practice Activities

[ACTIVITY: Form groups of 3-4 students. Each group selects one of South Sudan's ten states and designs a mini ethnographic study of a local market. Present your research plan to the class, addressing:
- Research questions and objectives
- Target participants and sampling strategy
- Data collection methods and instruments
- Ethical considerations and consent process
- Analysis plan and expected outputs

Be prepared to defend your methodological choices and respond to peer feedback.]

[REFLECTION: Reflect on your own positionality as a researcher. How do your ethnicity, gender, age, education level, and life experiences shape what you notice and how you interpret data? Write a brief reflexivity statement (200-300 words) that you would include in a research proposal.]
'''

def main():
    """Generate test PDF with educational elements."""
    print("🧪 Testing Educational Elements...")
    print("=" * 60)
    
    # Setup
    output_dir = "test_output/educational_elements"
    os.makedirs(output_dir, exist_ok=True)
    
    # Create metadata
    metadata = BookMetadata(
        title="Research Methodology Test",
        subtitle="Educational Elements Demonstration",
        author="Test Suite",
        publisher="PARJ Africa Publishers Ltd"
    )
    
    # Create formatter
    formatter = IntelligentBookFormatter(
        metadata=metadata,
        output_dir=output_dir,
        art_style='academic'
    )
    
    # Create test content
    content = create_test_content()
    
    # Add as chapter using ChapterContent
    print("📝 Adding test chapter...")
    from src.intelligent_book_formatter import ChapterContent
    chapter = ChapterContent(
        number=1,
        title="Research Methodology in South Sudan",
        content=content
    )
    formatter.add_chapter(chapter)
    
    # Generate PDF (just use filename, formatter already has output_dir)
    print(f"📄 Generating PDF...")
    
    try:
        pdf_path = formatter.generate_pdf("educational_elements_test.pdf")
        print(f"\n✅ SUCCESS! PDF generated at:")
        print(f"   {os.path.abspath(pdf_path)}")
        print("\n🔍 Visual Verification Checklist:")
        print("   - [ ] Activity boxes have orange border with 📝 icon")
        print("   - [ ] Reflection boxes have purple border with 💭 icon")
        print("   - [ ] Key term boxes have yellow dashed border with 📚 icon")
        print("   - [ ] Example boxes have green border with 💡 icon")
        print("   - [ ] Objectives box has blue border with 🎯 icon")
        print("   - [ ] Summary box has gray double border with 📋 icon")
        print("   - [ ] Think boxes have teal border with 🤔 icon")
        print("   - [ ] Extension boxes have red border with 🚀 icon")
        print("   - [ ] All boxes avoid page breaks")
        print("   - [ ] Text is readable with good contrast")
        
        return True
        
    except Exception as e:
        print(f"\n❌ ERROR generating PDF:")
        print(f"   {str(e)}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
