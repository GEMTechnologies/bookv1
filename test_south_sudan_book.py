"""
Test Script: Generate a beautiful South Sudan-focused academic book
with real images, diagrams, and contextually appropriate visualizations.
"""
import os
import sys

# Set environment variables for APIs

os.environ['DEEPSEEK_API_KEY'] = 'sk-28eb06d3fccd4da89bbf704c1f8a2c2f'
os.environ['OPENAI_API_KEY'] = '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'
os.environ['GEMINI_API_KEY'] = 'AIzaSyANGk8pjA3XvMNU93MHlS6J8nf-bW7GeQM'  # Imagen / Nano Banna

from src.intelligent_book_formatter import (
    IntelligentBookFormatter, 
    BookMetadata,
    ChapterContent
)
from src.context_aware_image_service import ContextAwareImageService
from src.visualization_service import VisualizationService, DiagramType

# Initialize services
image_service = ContextAwareImageService()
viz_service = VisualizationService(scheme="south_sudan")


def generate_diagrams():
    """Pre-generate diagrams for the book."""
    print("\n📊 Generating diagrams...")
    
    diagrams = {}
    
    # 1. Government Structure
    print("   → Government structure org chart")
    path = viz_service._get_cache_path("govt_structure", "org_chart")
    with open(path, 'w') as f:
        f.write(viz_service.generate_south_sudan_government_structure())
    diagrams['govt_structure'] = path
    
    # 2. Peace Process Timeline
    print("   → Peace process timeline")
    path = viz_service._get_cache_path("peace_timeline", "timeline")
    with open(path, 'w') as f:
        f.write(viz_service.generate_south_sudan_peace_timeline())
    diagrams['peace_timeline'] = path
    
    # 3. States Legend
    print("   → States legend")
    path = viz_service._get_cache_path("states_legend", "legend")
    with open(path, 'w') as f:
        f.write(viz_service.generate_south_sudan_states_map_legend())
    diagrams['states_legend'] = path
    
    # 4. Research Methodology Flowchart
    print("   → Research methodology flowchart")
    path = viz_service.create_diagram(
        "1. Problem Identification in Juba\n2. Literature Review\n3. Field Research Design\n4. Data Collection (Interviews)\n5. Qualitative Analysis\n6. Findings & Recommendations",
        title="Research Methodology Framework"
    )
    diagrams['methodology'] = path
    
    # 5. Conflict Analysis Framework
    print("   → Conflict analysis framework")
    path = viz_service.create_diagram(
        "Political Factors, Economic Drivers, Ethnic Tensions, External Influences, Resource Competition, Governance Failures",
        diagram_type=DiagramType.FRAMEWORK,
        title="Drivers of Conflict in South Sudan"
    )
    diagrams['conflict_framework'] = path
    
    # 6. Power Hierarchy
    print("   → Political power hierarchy")
    path = viz_service.create_diagram(
        "President\nVice Presidents\nState Governors\nCounty Commissioners\nPayam Administrators\nBoma Chiefs",
        diagram_type=DiagramType.PYRAMID,
        title="Political Administrative Hierarchy"
    )
    diagrams['hierarchy'] = path
    
    print(f"   ✅ Generated {len(diagrams)} diagrams")
    return diagrams


def create_south_sudan_book():
    """Create a comprehensive academic book about South Sudan."""
    
    # Generate diagrams first
    diagrams = generate_diagrams()
    
    # Book metadata with South Sudanese authors
    metadata = BookMetadata(
        title="Governance and Conflict in South Sudan",
        subtitle="An Analysis of State-Building, Militarization, and the Path to Sustainable Peace",
        author="Dr. Kuol Deng Majok & Prof. Nyandeng Garang Akol",
        publisher="University of Juba Academic Press",
        year=2024,
        dedication="To the resilient people of South Sudan—from Juba to Malakal, from Wau to Bor—whose unwavering hope for peace and prosperity inspires this work."
    )
    
    # Create formatter with image service and visualization service
    formatter = IntelligentBookFormatter(
        metadata=metadata,
        art_style='academic',
        output_dir='output',
        image_service=image_service,
        viz_service=viz_service
    )
    
    # =========================================================================
    # CHAPTER 1: Introduction and Background
    # =========================================================================
    chapter1_content = """
## Background to the Study

The Republic of South Sudan, which gained independence on 9 July 2011, represents one of the most significant nation-building experiments in contemporary African history. As the world's newest nation, South Sudan inherited a complex legacy of conflict, underdevelopment, and fractured governance that continues to shape its political trajectory. This study examines the intricate relationship between governance structures, military influence, and peacebuilding efforts in the post-independence era.

The journey to independence was marked by decades of liberation struggle. The Sudan People's Liberation Movement/Army (SPLM/A), led initially by Dr. John Garang de Mabior and later by General Salva Kiir Mayardit, waged a protracted guerrilla war against successive governments in Khartoum. The signing of the Comprehensive Peace Agreement (CPA) in Nairobi, Kenya, in January 2005 established the framework for the eventual referendum that led to independence.

[IMAGE: Map of South Sudan showing the ten states with Juba as the national capital]

## Statement of the Problem

Despite achieving independence, South Sudan has faced persistent challenges in establishing effective governance. The December 2013 crisis, which began as a political dispute within the SPLM, rapidly escalated into a devastating civil conflict. The fighting, which initially erupted in the capital Juba before spreading to Jonglei, Unity, and Upper Nile states, exposed fundamental weaknesses in the nascent state's institutional framework.

Dr. Lam Akol Ajawin, a prominent political figure and former foreign minister, observed that the crisis revealed "the primacy of military logic over civilian governance" in South Sudan's political culture. This militarization of politics has profound implications for democratic development and sustainable peace.

> The challenge facing South Sudan is not merely ending the violence, but fundamentally reimagining the relationship between military power and civilian authority in a society where armed struggle defined the path to nationhood.
> — Prof. Jok Madut Jok, University of Juba

## Research Objectives

The study pursued the following objectives:

1. To examine the historical evolution of governance structures in South Sudan from the CPA period to the present
2. To analyse the role of military actors in political decision-making processes
3. To evaluate the effectiveness of peace agreements, particularly the 2015 ARCSS and 2018 R-ARCSS
4. To identify pathways for strengthening civilian oversight of security forces
5. To propose policy recommendations for sustainable peace and democratic governance

[FLOWCHART: Research Question → Literature Review → Methodology Design → Data Collection → Analysis → Findings → Recommendations]

## Significance of the Study

This research contributes to the growing body of literature on post-conflict state-building in Africa. With an estimated 400,000 deaths and over four million displaced persons since 2013, understanding the drivers of conflict and pathways to peace in South Sudan carries urgent humanitarian significance.

The findings are relevant to policymakers in Juba, regional bodies such as the Intergovernmental Authority on Development (IGAD), and international stakeholders including the United Nations Mission in South Sudan (UNMISS) and the Troika countries (United States, United Kingdom, and Norway).

| Stakeholder | Role in Peace Process | Key Concerns |
|-------------|----------------------|--------------|
| Government of South Sudan | Primary party | Security, sovereignty |
| SPLM-IO | Opposition movement | Power-sharing, reforms |
| IGAD | Regional mediator | Stability, refugees |
| UNMISS | Peacekeeping, protection | Civilian safety |
| Troika | Diplomatic pressure | Accountability, aid |
| African Union | Continental oversight | AUPSC resolutions |

## Scope and Limitations

The study focused on the period from 2011 to 2023, encompassing the independence era, the 2013-2018 civil conflict, and the implementation phase of the Revitalized Agreement. Fieldwork was conducted primarily in Juba, with additional interviews in Malakal and Wau.

Key informants included government officials such as Hon. Michael Makuei Lueth (Minister of Information), civil society leaders including Edmund Yakani of the Community Empowerment for Progress Organization (CEPO), and academic experts from the University of Juba and the Sudd Institute.

[IMAGE: The city of Juba, capital of South Sudan, showing the Nile River and urban development]

## Theoretical Framework

This study employs a multi-theoretical approach combining:

1. **State-Building Theory**: Drawing on Charles Tilly's work on war-making and state-making, the study examines how armed conflict shapes institutional development.

2. **Civil-Military Relations**: Using Samuel Huntington's framework of objective civilian control, the research analyses patterns of military intervention in politics.

3. **Hybrid Political Orders**: Following Volker Boege's concept of hybrid political orders, the study recognizes the coexistence of formal state institutions with traditional authority structures.

4. **Peacebuilding Theory**: John Paul Lederach's framework of relationship-building guides the analysis of reconciliation processes.

[VENN: State-Building & Civil-Military Relations & Peacebuilding Theory]

[SIDEBAR: Key Theoretical Concepts]
**State-building**: The process of constructing or reconstructing governmental institutions capable of providing security, services, and representation.

**Militarization**: The extension of military influence into civilian spheres of governance and society.

**Hybrid governance**: Political arrangements that combine formal state structures with traditional or non-state authority systems.
[/SIDEBAR]

## Structure of the Study

The study is organized into six chapters. Following this introduction, Chapter 2 reviews relevant literature on conflict, governance, and peacebuilding in South Sudan and comparative African contexts. Chapter 3 outlines the research methodology, including the mixed-methods approach employed. Chapter 4 presents findings from document analysis and field interviews. Chapter 5 discusses these findings in relation to the theoretical framework and existing scholarship. Chapter 6 concludes with recommendations for policy and practice.

| Chapter | Title | Focus |
|---------|-------|-------|
| 1 | Introduction | Background, objectives, framework |
| 2 | Literature Review | Conflict studies, governance, peace |
| 3 | Methodology | Mixed methods, ethical considerations |
| 4 | Findings | Interview data, document analysis |
| 5 | Discussion | Interpretation, implications |
| 6 | Conclusions | Recommendations, future research |
"""

    formatter.add_chapter_from_markdown(
        number=1,
        title="Introduction and Background",
        markdown_content=chapter1_content,
        epigraph="A nation is not conquered until the hearts of its women are on the ground. Then it is finished, no matter how brave its warriors or how strong their weapons.",
        epigraph_author="Dinka Proverb"
    )
    
    # =========================================================================
    # CHAPTER 2: The Political Landscape
    # =========================================================================
    chapter2_content = """
## Historical Context of Governance

The governance challenges facing South Sudan cannot be understood without reference to the historical experience of marginalization during the Sudanese period. For over five decades, the southern regions were systematically excluded from national power structures, denied development resources, and subjected to policies of cultural and religious assimilation.

Dr. Douglas Hamilton Johnson, a leading historian of Sudan, documented how British colonial policies created structural divisions that successive post-independence governments in Khartoum exploited. The "Southern Policy" of the colonial era, which isolated the south from the north, ironically laid groundwork for distinct southern identity but also created educational and economic deficits that persist today.

[IMAGE: South Sudan independence celebration July 2011 with crowds and flags]

## The SPLM Legacy

The Sudan People's Liberation Movement, founded in 1983 under the leadership of Dr. John Garang de Mabior, articulated a vision of a "New Sudan"—a united, secular, and democratic country. However, following Garang's death in a helicopter crash in July 2005, the movement increasingly embraced separatism.

The transition from liberation movement to governing party proved difficult. As Øystein Rolandsen noted in his analysis of the SPLM:

> The movement that had fought for liberation carried within it the seeds of its own internal conflicts—regional rivalries, ethnic tensions, and competing visions of power that the struggle against Khartoum had temporarily suppressed.

Key figures in the post-independence SPLM included:

| Leader | Position | Ethnic Group | Political Stance |
|--------|----------|--------------|------------------|
| Salva Kiir Mayardit | President | Dinka (Warrap) | Government |
| Riek Machar Teny | First Vice President | Nuer (Unity) | Opposition |
| Pagan Amum Okiech | Secretary-General | Shilluk | Reform advocate |
| Rebecca Nyandeng de Mabior | MP, Widow of Garang | Dinka (Bor) | National unity |
| James Wani Igga | Vice President | Bari | Government |

## The 2013 Crisis

On 15 December 2013, fighting erupted at the Presidential Guard headquarters in Juba. President Kiir alleged that forces loyal to former Vice President Riek Machar had attempted a coup d'état—a claim Machar denied. Within hours, violence spread throughout the capital, with reports of ethnically-targeted killings particularly affecting Nuer civilians in Juba.

The crisis rapidly expanded beyond the capital. In Bor, the capital of Jonglei State, forces aligned with Machar seized control. Bentiu, the capital of oil-rich Unity State, became a battleground. Malakal, the largest city in Upper Nile State, changed hands multiple times between government and opposition forces.

[IMAGE: United Nations peacekeeping forces UNMISS providing humanitarian protection]

## Ethnic Dimensions of Conflict

While the 2013 crisis originated as a political dispute within the SPLM, it quickly acquired ethnic dimensions that complicated resolution. The two largest ethnic communities—Dinka and Nuer—found themselves on opposing sides, though both communities included individuals who rejected ethnic polarization.

Professor Mahmood Mamdani of Makerere University cautioned against reducing the conflict to "ancient tribal hatreds":

> What we witness in South Sudan is not inevitable ethnic warfare but the political mobilization of ethnicity by elites competing for state resources. The tragedy is that ordinary Dinka and Nuer are dying for the ambitions of their leaders.

The conflict affected all communities:

| Ethnic Group | Population % | Primary Impact | Key Concerns |
|--------------|--------------|----------------|--------------|
| Dinka | ~36% | Military, political | Land, cattle |
| Nuer | ~16% | Displacement, targeting | Protection, return |
| Shilluk | ~5% | Territory loss | Malakal, identity |
| Murle | ~2% | Inter-communal conflict | Disarmament |
| Equatorians | ~20% | Land grabbing, insecurity | Federalism |

[MATRIX: Dinka-led Government & Nuer Opposition & Shilluk Kingdom & Equatorian Federalists]

## Peace Efforts and Agreements

The international community, led by IGAD, launched mediation efforts in early 2014. The process, based in Addis Ababa, Ethiopia, proved protracted and frustrating. Multiple ceasefire agreements were signed and violated.

The Agreement on the Resolution of the Conflict in South Sudan (ARCSS), signed in August 2015, established a transitional government with power-sharing arrangements. However, implementation stalled, and violence resumed in July 2016 when fighting again erupted in Juba.

The Revitalized Agreement (R-ARCSS), signed in September 2018 in Khartoum, Sudan, represented another attempt at peace. Key provisions included:

[TIMELINE: 2014: IGAD Mediation Begins → 2015: ARCSS Signed → 2016: Juba Violence → 2018: R-ARCSS Signed]

[SIDEBAR: R-ARCSS Key Provisions]
• Unified transitional government
• 35 cabinet positions shared
• Security sector reforms
• Transitional justice mechanisms
• Constitutional review process
• Elections after transition
[/SIDEBAR]

## Current Governance Arrangements

As of 2024, the Revitalized Transitional Government of National Unity (RTGoNU) includes:

- **President**: Gen. Salva Kiir Mayardit
- **First Vice President**: Dr. Riek Machar Teny
- **Vice Presidents**: Five additional VPs representing different parties and regions
- **Cabinet**: 35 ministers allocated according to R-ARCSS formula

The transitional period has been extended multiple times as parties struggle to implement key benchmarks, including unification of armed forces and drafting of a permanent constitution.

[CYCLE: Peace Agreement → Implementation → Challenges → Renegotiation → New Agreement]

[COMPARISON: Centralized Government, Fast decisions, Uniform policy, Strong military vs Decentralized Government, Local autonomy, Regional variation, Ethnic balance]

| Institution | Status | Key Challenge |
|-------------|--------|---------------|
| Unified Command | Partially implemented | Integration of forces |
| Constitution Commission | Active | Consensus on federalism |
| Transitional Justice | Pending | Political will |
| National Elections | Delayed | Security, registration |
| Economic Reforms | Limited progress | Oil dependency |

## The Role of Traditional Authority

South Sudan's governance landscape includes significant traditional authority structures. Chiefs, elders, and customary courts play essential roles in dispute resolution, land management, and community governance.

Paramount Chief Kuol Manyang Juuk of the Bor Dinka observed:

> Our people trust the chiefs more than government officials. When there is a dispute over cattle or land, they come to us. The government courts are far away and speak in English. We speak the language of our ancestors.

The 2011 Transitional Constitution recognized customary law alongside statutory law, creating a plural legal system. However, tensions persist between traditional and formal governance mechanisms, particularly regarding women's rights, land tenure, and criminal justice.

[PYRAMID: National Government → State Governments → County Administration → Payam Level → Boma Level → Village Chiefs]

[IMAGE: South Sudanese traditional chiefs and elders in traditional attire during community meeting]
"""

    formatter.add_chapter_from_markdown(
        number=2,
        title="The Political Landscape of South Sudan",
        markdown_content=chapter2_content,
        epigraph="We fought for freedom, but freedom means nothing without the institutions to protect it.",
        epigraph_author="Dr. John Garang de Mabior"
    )
    
    # Generate the PDF
    print("\n📚 Generating beautiful PDF book...")
    pdf_path = formatter.generate_pdf("South_Sudan_Governance_Study.pdf")
    
    print(f"\n✅ Book generated successfully!")
    print(f"   📄 PDF: {pdf_path}")
    print(f"   📊 Diagrams: {len(diagrams)} SVG files in output/diagrams/")
    print(f"\n   Open with: xdg-open {pdf_path}")
    
    return pdf_path


if __name__ == "__main__":
    create_south_sudan_book()
