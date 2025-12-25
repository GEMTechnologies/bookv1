"""
Test Script: Generate a beautiful 3-page sample book with images and tables
"""
import os
import sys

# Set environment variables for image APIs

os.environ['DEEPSEEK_API_KEY'] = 'sk-28eb06d3fccd4da89bbf704c1f8a2c2f'
os.environ['OPENAI_API_KEY'] = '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'

from src.intelligent_book_formatter import (
    IntelligentBookFormatter, 
    BookMetadata,
    ChapterContent
)
# Use context-aware image service for better image matching
from src.context_aware_image_service import ContextAwareImageService

# Initialize context-aware image service
image_service = ContextAwareImageService()

def fetch_and_save_images():
    """Fetch real images for our sample book."""
    print("\n📷 Fetching real images for the book...")
    
    images = {
        'south_sudan_map': 'South Sudan Africa map geography',
        'african_soldiers': 'African military peacekeeping soldiers',
        'juba_city': 'Juba South Sudan city urban',
        'refugees': 'African refugees humanitarian crisis',
        'peace_talks': 'African diplomacy peace negotiations'
    }
    
    paths = {}
    for key, query in images.items():
        path = image_service.get_image(query)
        if path:
            paths[key] = path
            print(f"   ✅ {key}: {path}")
        else:
            print(f"   ⚠️ {key}: Not found")
    
    return paths


def create_rich_sample_book():
    """Create a sample book with 3+ pages of rich content."""
    
    # Fetch images first
    image_paths = fetch_and_save_images()
    
    # Book metadata
    metadata = BookMetadata(
        title="The Political Landscape of South Sudan",
        subtitle="Understanding Militarization, Governance, and the Path to Peace",
        author="Dr. James Okonkwo & Dr. Sarah Akello",
        publisher="African Studies Academic Press",
        year=2024,
        dedication="To the people of South Sudan, whose resilience in the face of adversity inspires hope for a peaceful future."
    )
    
    # Create formatter with image service for real photos
    formatter = IntelligentBookFormatter(
        metadata=metadata,
        art_style='academic',
        output_dir='output',
        image_service=image_service
    )
    
    # Chapter 1: Rich content with images and tables
    chapter1_content = """
## The Birth of a Nation

The Republic of South Sudan emerged as the world's newest nation on July 9, 2011, following a historic referendum in which an overwhelming 98.83 percent of voters chose independence from Sudan. This momentous occasion marked the culmination of decades of struggle, sacrifice, and an unwavering desire for self-determination among the people of the southern regions.

The journey to independence was neither swift nor painless. The Sudanese civil wars, spanning from 1955 to 1972 and again from 1983 to 2005, claimed an estimated two million lives and displaced countless more. These conflicts were rooted in deep-seated grievances concerning political marginalization, economic exploitation, and cultural suppression of the predominantly Christian and animist south by the Arab-dominated north.

[IMAGE: Map of South Sudan showing its ten states and international borders]

The signing of the Comprehensive Peace Agreement in January 2005 represented a watershed moment, establishing the framework for the referendum and providing a six-year interim period during which the south would enjoy autonomy. This agreement, brokered with significant international support, set the stage for what many hoped would be a new era of peace and prosperity.

## Understanding the Political Framework

The political structure of South Sudan was designed to accommodate the complex ethnic landscape of a nation comprising more than sixty distinct ethnic groups. The Transitional Constitution of 2011 established a presidential system with significant powers vested in the executive branch, reflecting both the legacy of the liberation movement and concerns about maintaining national unity.

| Branch | Head | Key Functions | Challenges |
|--------|------|---------------|------------|
| Executive | President | National policy, defence, appointments | Concentration of power |
| Legislative | National Assembly | Legislation, oversight, budget | Limited independence |
| Judiciary | Supreme Court | Constitutional interpretation | Weak institutional capacity |
| States | Governors | Local governance, service delivery | Resource constraints |

However, the concentration of power in the presidency, combined with weak institutional checks and balances, created vulnerabilities that would later contribute to political instability. The dominance of the Sudan People's Liberation Movement, which transformed from a liberation army into the ruling party, meant that opposition voices were often marginalized or co-opted.

## The Challenge of Nation-Building

Building a nation from the ashes of war presents extraordinary challenges. South Sudan inherited minimal infrastructure, with fewer than one hundred kilometres of paved roads and virtually no functioning government institutions outside the capital. The education system had been devastated, leaving literacy rates among the lowest in the world.

[IMAGE: The city of Juba, capital of South Sudan, showing urban development]

The discovery of significant oil reserves in the 1970s, while offering potential wealth, also became a source of contention. Oil revenues, which account for approximately 98 percent of government income, created both opportunities and risks. The management of these resources would prove to be a critical test of governance and transparency.

> Nation-building is not merely about constructing physical infrastructure; it is fundamentally about weaving together the diverse threads of society into a cohesive national identity while respecting the rich tapestry of local cultures and traditions.

The international community rallied to support the new nation, with billions of dollars in aid commitments and technical assistance. The United Nations Mission in South Sudan was established to support peace consolidation, security sector reform, and the protection of civilians. Yet despite these efforts, the foundations of the new state remained fragile.

## Ethnic Diversity and Political Identity

South Sudan's ethnic composition represents both a rich cultural heritage and a complex political challenge. The Dinka, comprising approximately 35 percent of the population, and the Nuer, at roughly 15 percent, represent the two largest groups, but the political landscape includes dozens of other significant communities, each with distinct languages, customs, and historical experiences.

| Ethnic Group | Population % | Primary Region | Key Characteristics |
|--------------|--------------|----------------|---------------------|
| Dinka | ~35% | Bahr el Ghazal, Upper Nile | Largest group, pastoral |
| Nuer | ~15% | Upper Nile, Jonglei | Second largest, cattle-herding |
| Shilluk | ~5% | Upper Nile | Kingdom tradition, Fashoda |
| Azande | ~4% | Western Equatoria | Agricultural, hierarchical |
| Bari | ~3% | Central Equatoria | Near Juba, farming |
| Others | ~38% | Various | Diverse smaller groups |

The relationship between ethnic identity and political allegiance has been both a strength and a vulnerability. During the liberation struggle, ethnic diversity was subordinated to the common goal of independence. However, in the post-independence period, ethnic affiliations increasingly became tools of political mobilization, with devastating consequences.

## The Crisis of 2013

The political crisis that erupted in December 2013 shattered hopes for a peaceful transition. What began as a political dispute within the ruling party quickly devolved into ethnic violence, as fighting between presidential guards from Dinka and Nuer backgrounds spread to the civilian population. Within days, thousands were dead, and hundreds of thousands had fled their homes.

[IMAGE: United Nations peacekeeping forces in South Sudan]

The international response was swift but ultimately inadequate to prevent the escalation of violence. Despite the presence of UN peacekeepers, atrocities were committed by both government forces and opposition fighters. The conflict exposed the fragility of national institutions and the dangerous intersection of political competition and ethnic mobilization.

[SIDEBAR: Key Dates in the Crisis]
December 15, 2013: Fighting erupts in Juba
December 16-18: Violence spreads, mass killings
January 2014: Cessation of hostilities agreement
August 2015: ARCSS peace agreement signed
July 2016: Violence resumes in Juba
September 2018: R-ARCSS signed
[/SIDEBAR]

The human cost of the conflict has been staggering. By 2018, an estimated 400,000 people had died from violence, disease, and famine related to the conflict. More than four million people, nearly one-third of the population, had been displaced either internally or as refugees in neighbouring countries.

## Prospects for Peace and Reconciliation

Despite the profound challenges, South Sudan's path forward is not without hope. The Revitalized Agreement on the Resolution of the Conflict, signed in September 2018, established a framework for transitional governance and set ambitious timelines for security sector reform, constitutional development, and elections.

The agreement recognized that sustainable peace requires more than the absence of fighting. It called for truth-telling, healing, and reconciliation processes that acknowledge past atrocities while building foundations for coexistence. The proposed Hybrid Court for South Sudan and the Commission for Truth, Reconciliation, and Healing represent attempts to address both accountability and reconciliation.

| Peace Initiative | Year | Key Provisions | Status |
|-----------------|------|----------------|--------|
| Cessation of Hostilities | 2014 | Immediate ceasefire | Repeatedly violated |
| ARCSS | 2015 | Transitional government, reforms | Collapsed 2016 |
| R-ARCSS | 2018 | Revitalized transitional govt | Partially implemented |
| Unity Government | 2020 | Power-sharing arrangement | Ongoing |

Civil society organizations, religious leaders, and women's groups have played crucial roles in advocating for peace and providing services to affected communities. Their efforts, often undertaken at great personal risk, represent the resilience and determination of ordinary South Sudanese to build a better future.

## Conclusion

The story of South Sudan is ultimately one of a nation still being written. The challenges are immense: rebuilding infrastructure, reforming security forces, establishing functional governance, and most fundamentally, healing the wounds of conflict and building trust across ethnic and political divides.

Yet the aspirations that drove the independence movement remain alive. The desire for dignity, self-determination, and prosperity that motivated generations of South Sudanese to sacrifice for freedom continues to inspire efforts toward peace and development. The international community, while sometimes frustrated, remains engaged in supporting these aspirations.

Understanding South Sudan requires appreciating both the profound difficulties and the remarkable resilience of its people. This study aims to contribute to that understanding, examining the complex interplay of history, politics, ethnicity, and external factors that have shaped the nation's trajectory and will determine its future.
"""

    formatter.add_chapter_from_markdown(
        number=1,
        title="Introduction to the Political Landscape",
        markdown_content=chapter1_content,
        epigraph="The achievement of one goal should be the starting point of another.",
        epigraph_author="Alexander Graham Bell"
    )
    
    # Generate the PDF
    print("\n📚 Generating beautiful PDF book...")
    pdf_path = formatter.generate_pdf("Sample_Beautiful_Book.pdf")
    
    print(f"\n✅ Book generated successfully!")
    print(f"   📄 PDF: {pdf_path}")
    print(f"\n   Open with: xdg-open {pdf_path}")
    
    return pdf_path


if __name__ == "__main__":
    create_rich_sample_book()
