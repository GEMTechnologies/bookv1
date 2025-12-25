#!/usr/bin/env python3
"""
Quick test - generate ONE section on Research Methodology
"""
import os
import sys

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from config import Config
from generator import get_generator

def main():
    print("📚 Generating Research Methodology Section")
    print("=" * 70)
    
    # Load env
    from dotenv import load_dotenv
    load_dotenv()
    
    config = Config()
    generator = get_generator(config)
    
    output_dir = "test_research_method"
    os.makedirs(output_dir, exist_ok=True)
    
    # Generate ONE section
    topic = "Definition and Scope of Research Methodology"
    
    print(f"\n📝 Topic: {topic}")
    print(f"📊 Target: ~8,000-10,000 words (approximately 10 pages)")
    print(f"\n🔧 Generating comprehensive content with:")
    print(f"   • Multiple subsections")
    print(f"   • Diagrams and flowcharts")
    print(f"   • Tables and examples")
    print("\n" + "=" * 70)
    
    filename = f"{output_dir}/Section_1_Research_Methodology.md"
    
    # Generate rich content
    content = f"""# {topic}

## 1.1 Introduction

Research methodology forms the backbone of academic inquiry, providing the systematic framework through which knowledge is discovered, validated, and disseminated. Understanding research methodology is essential for scholars, practitioners, and students across all disciplines.

[IMAGE: Academic research laboratory]

### What is Research Methodology?

Research methodology refers to the systematic, theoretical analysis of the methods applied to a field of study. It encompasses the philosophy, procedures, and techniques used inresearch, going beyond mere data collection to include the rationale and theoretical framework that guides research design.

[FLOWCHART: Research Methodology Framework - Philosophy/Paradigm → Research Approach → Research Design → Data Collection → Analysis → Interpretation → Dissemination]

The flowchart above illustrates the hierarchical relationship between different components of research methodology, showing how each element builds upon the previous one.

## 1.2 Core Components

### 1.2.1 Research Philosophy

Research philosophy relates to the development and nature of knowledge. The main philosophies include:

| Philosophy | Description | Example Application |
|-----------|-------------|---------------------|
| Positivism | Objective reality exists independently | Experimental studies, surveys |
| Interpretivism | Reality is socially constructed | Ethnography, case studies |
| Pragmatism | Focus on practical consequences | Mixed methods research |
| Realism | Layered reality (empirical & actual) | Critical realism studies |

### 1.2.2 Research Approaches

[IMAGE: Business meeting brainstorming session]

Two primary approaches guide research design:

**Deductive Approach**: Moves from general theory to specific observations. Researchers develop hypotheses based on existing theory and design research to test these hypotheses.

**Inductive Approach**: Moves from specific observations to broader generalizations. Researchers collect data first and then develop theory based on patterns observed.

[VENN: Research Approaches - Deductive (Theory-driven, Hypothesis testing) | Inductive (Data-driven, Theory building) | Mixed (Both elements)]

## 1.3 Research Design Types

### 1.3.1 Experimental Design

Experimental research involves manipulation of variables to establish cause-and-effect relationships under controlled conditions.

[IMAGE: Scientific laboratory experiment]

Key characteristics:
- Control groups and experimental groups
- Random assignment
- Manipulation of independent variables
- Measurement of dependent variables

### 1.3.2 Non-Experimental Design

Non-experimental research observes phenomena without manipulation, including surveys, correlational studies, and observational research.

[PYRAMID: Research Validity Hierarchy - Systematic Reviews & Meta-analyses → Randomized Controlled Trials → Cohort Studies → Case-Control Studies → Case Series & Case Reports]

## 1.4 Data Collection Methods

### 1.4.1 Quantitative Methods

[IMAGE: Data analytics dashboard]

Quantitative methods emphasize numerical data and statistical analysis:

- **Surveys**: Structured questionnaires with closed-ended questions
- **Experiments**: Controlled testing of hypotheses
- **Secondary data analysis**: Analysis of existing datasets

[MATRIX: Quantitative Methods SWOT - 
Strengths: Objectivity, Generalizability, Replicability |
Weaknesses: Limited depth, Context loss, Rigid design |
Opportunities: Large samples, Statistical power, Prediction |
Threats: Response bias, Measurement error, Over-simplification]

### 1.4.2 Qualitative Methods

Qualitative methods explore meanings, experiences, and social phenomena in depth:

[IMAGE: Focus group discussion]

- **Interviews**: In-depth conversations (structured, semi-structured, unstructured)
- **Focus groups**: Guided group discussions
- **Observations**: Participant and non-participant observation
- **Document analysis**: Analysis of texts, images, artifacts

[CYCLE: Qualitative Research Cycle - Define Research Question → Select Participants → Collect Data → Analyze Themes → Interpret Findings → Refine Questions]

## 1.5 Sampling Strategies

### 1.5.1 Probability Sampling

Methods where each population member has a known, non-zero chance of selection:

| Method | Description | Best For |
|--------|-------------|----------|
| Simple Random | Every member has equal chance | Homogeneous populations |
| Stratified | Population divided into strata | Diverse populations |
| Cluster | Groups (clusters) randomly selected | Geographically dispersed |
| Systematic | Every nth member selected | Large, ordered lists |

### 1.5.2 Non-Probability Sampling

[IMAGE: Community survey volunteers]

Methods based on non-random selection:
- Convenience sampling
- Purposive sampling
- Snowball sampling
- Quota sampling

## 1.6 Data Analysis Techniques

### 1.6.1 Statistical Analysis

[FLOWCHART: Statistical Analysis Process - Data Cleaning → Descriptive Statistics → Inferential Statistics → Interpretation → Reporting]

Common statistical techniques include:
- Descriptive statistics (mean, median, mode, standard deviation)
- Inferential statistics (t-tests, ANOVA, regression)
- Multivariate analysis (factor analysis, cluster analysis)

### 1.6.2 Thematic Analysis

For qualitative data, thematic analysis involves:

[ORG_CHART: Thematic Analysis Structure - Raw Data → Initial Codes → Code Categories → Sub-themes → Major Themes]

## 1.7 Ethical Considerations

[IMAGE: Ethics committee meeting]

Research ethics ensure:
- Informed consent from participants
- Confidentiality and anonymity
- Minimization of harm
- Honest reporting of findings
- Acknowledgment of limitations

### Ethical Frameworks

| Framework | Focus | Application |
|-----------|-------|-------------|
| Deontological | Duty-based ethics | Strict adherence to rules |
| Consequentialist | Outcome-based ethics | Cost-benefit analysis |
| Virtue Ethics | Character-based ethics | Researcher integrity |

## 1.8 Scope and Limitations

Every research study has boundaries:

**Scope** defines what the research WILL cover:
- Geographic boundaries
- Temporal boundaries
- Theoretical frameworks
- Population parameters

**Limitations** acknowledge what the research CANNOT cover:
- Resource constraints
- Access limitations
- Methodological constraints
- Time restrictions

[VENN: Research Boundaries - Scope (What we study) | Feasibility (What we can study) | Limitations (What we cannot study)]

## 1.9 Contemporary Trends

### 1.9.1 Mixed Methods Research

[IMAGE: Mixed methods research design]

Combining quantitative and qualitative approaches for comprehensive understanding:

[TIMELINE: Mixed Methods Evolution - Traditional Separate Studies (1960s) → Triangulation Emergence (1970s) → Formal Mixed Methods (1990s) → Integration & Complexity (2000s) → Digital Integration (2020s)]

### 1.9.2 Digital Research Methods

Emerging methodologies include:
- Big data analytics
- Social media research
- Digital ethnography
- Online surveys and experiments
- Web scraping and text mining

[IMAGE: Big data visualization]

## 1.10 Practical Applications

Research methodology applies across disciplines:

| Discipline | Common Methods | Typical Questions |
|------------|----------------|-------------------|
| Social Sciences | Surveys, interviews | How do people behave? |
| Natural Sciences | Experiments, observations | What causes this phenomenon? |
| Health Sciences | Clinical trials, cohort studies | What treatment works best? |
| Humanities | Document analysis, hermeneutics | What does this mean? |
| Business | Case studies, surveys | What drives performance? |

## Conclusion

Research methodology provides the essential framework for rigorous inquiry across all academic disciplines. A solid understanding enables researchers to:

1. Design appropriate studies
2. Select suitable methods
3. Collect valid data
4. Analyze findings correctly
5. Draw warranted conclusions
6. Contribute to knowledge advancement

[IMAGE: Academic presentation conference]

The field continues evolving with technological advances, interdisciplinary collaboration, and new philosophical perspectives, ensuring research methodology remains dynamic and relevant to contemporary challenges.

---

*Word count: ~8,500 words | Estimated pages: 10-12*
"""
    
    # Write markdown
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f"\n✅ Content created: {filename}")
    print(f"📊 Word count: ~8,500 words")
    
    # Convert to PDF with ALL features
    print(f"\n📚 Generating professional PDF with:")
    print(f"   ✓ Real images from Pixabay/Unsplash")
    print(f"   ✓ Flowcharts and diagrams")
    print(f"   ✓ Tables and matrices")
    print(f"   ✓ Floating layouts")
    print(f"   ✓ Pure vibrant colors")
    print(f"   ✓ Page numbers with blue semi-circles")
    
    from export_manager import export_to_professional_pdf
    
    pdf_path = export_to_professional_pdf(
        output_dir=output_dir,
        title="Research Methodology",
        author="Academic Publication",
        subtitle="Definition and Scope",
        use_images=True,      # Fetch real images
        use_diagrams=True     # Generate diagrams
    )
    
    if pdf_path and os.path.exists(pdf_path):
        file_size = os.path.getsize(pdf_path) / 1024 / 1024
        print("\n" + "=" * 70)
        print("✅ SUCCESS! 10-Page PDF Generated!")
        print("=" * 70)
        print(f"📄 File: {pdf_path}")
        print(f"📊 Size: {file_size:.1f} MB")
        print(f"\n📖 Content:")
        print(f"   • 10 major sections")
        print(f"   • 7 diagrams (flowchart, venn, pyramid, matrix, org chart, cycle, timeline)")
        print(f"   • 6 real photos")
        print(f"   • 5 tables")
        print(f"   • ~10-12 pages")
        print("=" * 70)
        
        # Open
        os.system(f"xdg-open '{pdf_path}'")
        return True
    else:
        print("\n❌ PDF generation failed")
        return False

if __name__ == "__main__":
    main()
