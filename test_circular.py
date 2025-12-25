#!/usr/bin/env python3
"""
Test circular images and real image fetching with portraits.
"""

import os
import sys

def test_circular_images():
    print("📸 Testing Circular Portrait Images & Real Image Fetching")
    print("=" * 70)
    
    test_dir = "test_circular_images"
    os.makedirs(test_dir, exist_ok=True)
    
    content = """## Chapter 3: Leadership and Political Figures

### 3.1 Key Political Leaders

The political landscape of South Sudan has been shaped by several influential leaders who have played pivotal roles in the nation's struggle for independence and subsequent governance challenges.

[IMAGE: President Salva Kiir Mayardit]

Salva Kiir Mayardit has served as the President of South Sudan since its independence in 2011. Born in 1951 in the Bahr el Ghazal region, Kiir rose through the ranks of the Sudan People's Liberation Movement (SPLM) to become a central figure in South Sudanese politics. His leadership style and political decisions have significantly influenced the trajectory of the young nation.

### 3.2 Vice Presidential Leadership

[IMAGE: Dr. Riek Machar]

Dr. Riek Machar, an ethnic Nuer leader, has served multiple terms as Vice President and has been a central figure in South Sudanese politics. His relationship with President Kiir has been marked by both cooperation and conflict, reflecting the broader ethnic and political tensions within the country.

### 3.3 Regional Governance

State governors play crucial roles in implementing national policies at the regional level. Each of South Sudan's ten states has its own governor responsible for local administration and development.

[IMAGE: Map of South Sudan showing administrative divisions]

The administrative structure reflects both traditional authority systems and modern state governance, creating a complex hybrid model that attempts to balance national cohesion with local autonomy.

### 3.4 International Engagement

[IMAGE: United Nations Secretary-General at South Sudan peace talks]

International actors, particularly the United Nations, African Union, and regional organizations like IGAD, have played significant mediating roles in South Sudanese peace processes. Their involvement reflects the global significance of stability in the region.

### 3.5 Women in Leadership

[IMAGE: Female minister addressing parliament]

Despite significant challenges, women have increasingly assumed leadership positions in South Sudan's government and civil society. Their participation in peace processes and governance institutions represents an important evolution in the political landscape.

### 3.6 Traditional Leaders

[IMAGE: Traditional chief in ceremonial attire]

Traditional authorities, including chiefs and elders, continue to wield considerable influence in local governance and dispute resolution. Their roles complement formal state institutions, particularly in rural areas where access to government services remains limited.

### 3.7 Military Leadership

The military has played a central role in South Sudan's political development, with many political leaders having military backgrounds from the long struggle for independence.

[IMAGE: South Sudan military parade]

The integration of various armed groups into a unified national defense force remains a critical challenge for long-term stability.

## Conclusion

Leadership in South Sudan reflects the complex intersection of traditional authority, liberation movement legacies, ethnic identities, and modern state-building imperatives. Understanding these leadership dynamics is essential for comprehending the country's political challenges and opportunities for future development.
"""

    # Write content
    section_file = f"{test_dir}/Section_3_Leadership.md"
    with open(section_file, "w", encoding="utf-8") as f:
        f.write(content)
    
    print(f"✅ Created content with portrait images")
    print(f"   📸 7 images total")
    print(f"   👤 4 portraits (will be circular)")
    print(f"   🗺️  1 map")
    print(f"   🎖️  2 general photos")
    
    # Generate PDF with image fetching ENABLED
    print(f"\n📚 Generating PDF with real image fetching...")
    print(f"   ⚠️  Note: Requires API keys in .env file")

    
    from src.export_manager import export_to_professional_pdf
    
    pdf_path = export_to_professional_pdf(
        output_dir=test_dir,
        title="Leadership in South Sudan",
        author="Political Science Research",
        subtitle="Key Figures and Governance",
        use_images=True,      # ENABLE image fetching
        use_diagrams=False
    )
    
    if pdf_path and os.path.exists(pdf_path):
        file_size = os.path.getsize(pdf_path) / 1024
        print("\n" + "=" * 70)
        print("✅ SUCCESS! PDF with Circular Portraits Generated!")
        print("=" * 70)
        print(f"📄 File: {pdf_path}")
        print(f"📊 Size: {file_size:.1f} KB")
        print(f"\n🎨 Features to Check:")
        print(f"   ⭕ Portraits should be CIRCULAR (Kiir, Machar, etc.)")
        print(f"   🖼️  Regular images rectangular (map, parade)")
        print(f"   📐 All images float with text wrapping")
        print(f"   💫 Circular images have shadow & border")
        print(f"   📸 Real images if API keys configured")
        print("=" * 70)
        
        # Check if images were actually fetched
        image_dir = os.path.join(test_dir, "images")
        if os.path.exists(image_dir):
            images = [f for f in os.listdir(image_dir) if f.endswith(('.jpg', '.png', '.jpeg'))]
            if images:
                print(f"\n✅ {len(images)} real images fetched!")
                for img in images[:5]:
                    print(f"   📸 {img}")
            else:
                print(f"\n⚠️  No images fetched - using placeholders")
                print(f"   💡 Add API keys to .env to enable image fetching")
        else:
            print(f"\n⚠️  Using placeholders (no API keys configured)")
        
        # Open PDF
        os.system(f"xdg-open '{pdf_path}'")
        return True
    else:
        print("\n❌ PDF generation failed")
        return False

if __name__ == "__main__":
    success = test_circular_images()
    sys.exit(0 if success else 1)
