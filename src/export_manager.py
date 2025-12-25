"""
Export Manager - Convert markdown to DOCX and PDF
"""
import os
import subprocess

def export_to_docx(md_file: str, output_file: str = None) -> bool:
    """
    Export markdown to DOCX using pandoc.
    
    Args:
        md_file: Path to markdown file
        output_file: Optional output path (default: same name with .docx)
    
    Returns:
        True if successful
    """
    if output_file is None:
        output_file = md_file.replace('.md', '.docx')
    
    try:
        # Check if pandoc is installed
        result = subprocess.run(['which', 'pandoc'], capture_output=True)
        if result.returncode != 0:
            print("❌ Pandoc not installed. Install with: sudo apt install pandoc")
            return False
        
        # Convert
        cmd = ['pandoc', md_file, '-o', output_file]
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode == 0:
            print(f"✅ Exported to DOCX: {output_file}")
            return True
        else:
            print(f"❌ Export failed: {result.stderr}")
            return False
    
    except Exception as e:
        print(f"❌ Export error: {e}")
        return False

def export_to_pdf(md_file: str, output_file: str = None) -> bool:
    """
    Export markdown to PDF using pandoc.
    
    Args:
        md_file: Path to markdown file
        output_file: Optional output path (default: same name with .pdf)
    
    Returns:
        True if successful
    """
    if output_file is None:
        output_file = md_file.replace('.md', '.pdf')
    
    try:
        # Check if pandoc is installed
        result = subprocess.run(['which', 'pandoc'], capture_output=True)
        if result.returncode != 0:
            print("❌ Pandoc not installed. Install with: sudo apt install pandoc")
            return False
        
        # Convert
        cmd = ['pandoc', md_file, '-o', output_file, '--pdf-engine=xelatex']
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode == 0:
            print(f"✅ Exported to PDF: {output_file}")
            return True
        else:
            print(f"❌ Export failed: {result.stderr}")
            print("💡 Tip: Install LaTeX with: sudo apt install texlive-xetex")
            return False
    
    except Exception as e:
        print(f"❌ Export error: {e}")
        return False

def combine_sections(output_dir: str = "output") -> str:
    """
    Combine all Section_*.md files into Complete_Textbook.md
    """
    print("\n📚 Combining sections into Complete_Textbook.md...")
    
    # Find all section files
    section_files = []
    for f in os.listdir(output_dir):
        if f.startswith("Section_") and f.endswith(".md"):
            # Extract section number for sorting
            try:
                num = int(f.split('_')[1])
                section_files.append((num, os.path.join(output_dir, f)))
            except ValueError:
                continue
    
    # Sort by section number
    section_files.sort(key=lambda x: x[0])
    
    if not section_files:
        print("⚠️  No sections found to combine.")
        return None
        
    complete_path = os.path.join(output_dir, "Complete_Textbook.md")
    
    with open(complete_path, 'w', encoding='utf-8') as outfile:
        outfile.write("# Complete Textbook\n\n")
        outfile.write(f"*Generated: {os.path.basename(output_dir)}*\n\n")
        
        for num, filepath in section_files:
            with open(filepath, 'r', encoding='utf-8') as infile:
                content = infile.read()
                outfile.write(content)
                outfile.write("\n\n---\n\n") # Page break equivalent
    
    print(f"✅ Combined {len(section_files)} sections into: {complete_path}")
    return complete_path

def auto_export_all(output_dir: str = "output"):
    """
    Automatically export all markdown files to DOCX and PDF.
    """
    print("\n📦 Auto-exporting all sections...")
    
    # First, combine everything
    complete_file = combine_sections(output_dir)
    
    md_files = []
    for file in os.listdir(output_dir):
        if file.endswith('.md') and file.startswith('Section_'):
            md_files.append(os.path.join(output_dir, file))
    
    if complete_file:
        md_files.append(complete_file)
    
    success_count = 0
    
    # Import DOCX generator here to avoid circular imports if any
    try:
        from src.docx_generator import auto_convert_to_docx
    except ImportError:
        print("❌ python-docx not found. Cannot export.")
        return

    for md_file in md_files:
        if auto_convert_to_docx(md_file):
            success_count += 1
    
    print(f"\n✅ Exported {success_count}/{len(md_files)} files to DOCX")
    
    # Try PDF (optional, may fail if LaTeX not installed)
    # print("\n📄 Attempting PDF export...")
    # if complete_file:
    #    export_to_pdf(complete_file)


def export_to_professional_pdf(
    output_dir: str = "output",
    title: str = "Complete Textbook",
    author: str = "Generated by AI",
    subtitle: str = "",
    use_images: bool = True,
    use_diagrams: bool = True,
    disable_fallback: bool = False
) -> str:
    """
    Export combined textbook to a beautiful professional PDF using IntelligentBookFormatter.
    
    Args:
        output_dir: Directory containing Section_*.md files
        title: Book title
        author: Author name(s)
        subtitle: Optional subtitle
        use_images: Whether to fetch images for content
        use_diagrams: Whether to generate diagrams for content
        disable_fallback: Whether to skip CSS diagram placeholders if service fails
    
    Returns:
        Path to generated PDF or None on failure
    """
    try:
        from src.intelligent_book_formatter import IntelligentBookFormatter, BookMetadata
        from src.visualization_service import VisualizationService
    except ImportError as e:
        print(f"❌ Cannot import intelligent formatter: {e}")
        print("   Run: pip install weasyprint jinja2")
        return None
    
    print("\n📚 Generating professional PDF book...")
    
    # Initialize services
    viz_service = None
    image_service = None
    
    if use_diagrams:
        try:
            viz_service = VisualizationService(scheme="south_sudan")
            print("   ✅ Diagram generation enabled")
        except Exception as e:
            print(f"   ⚠️ Diagram service not available: {e}")
    
    if use_images:
        try:
            # Let the formatter auto-initialize ContextAwareImageService if available
            print("   ✅ Image generation enabled (Context-Aware)")
        except Exception as e:
            print(f"   ⚠️ Image service not available: {e}")
    
    # Create metadata
    metadata = BookMetadata(
        title=title,
        subtitle=subtitle,
        author=author,
        publisher="Parj Africa Publishers Ltd",
        year=2024
    )
    
    # Create formatter
    formatter = IntelligentBookFormatter(
        metadata=metadata,
        art_style='academic',
        output_dir=output_dir,
        image_service=image_service,
        viz_service=viz_service,
        unit_label="Section",  # Display as Section not Chapter
    )

    
    # Find and sort section/chapter files
    section_files = []
    
    # 1. Look for flat structure (Section_1.md or Chapter_1.md)
    for f in os.listdir(output_dir):
        if (f.startswith("Section_") or f.startswith("Chapter_")) and f.endswith(".md"):
            try:
                # Extract number from filename
                parts = f.split('_')
                num = int(parts[1])
                section_files.append((num, os.path.join(output_dir, f)))
            except (ValueError, IndexError):
                continue
    
    # 2. If no flat files found, look for nested Chapter folders
    if not section_files:
        for f in os.listdir(output_dir):
            try:
                folder_path = os.path.join(output_dir, f)
                if f.startswith("Chapter_") and os.path.isdir(folder_path):
                    # Extract chapter number (handle both "Chapter_1" and "Chapter_1_Title")
                    chapter_parts = f.split('_')
                    if chapter_parts[1].isdigit():
                        num = int(chapter_parts[1])
                        # Look for Complete_Chapter_*.md file first (preferred)
                        found = False
                        for subf in os.listdir(folder_path):
                            if 'Complete' in subf and subf.endswith('.md'):
                                section_files.append((num, os.path.join(folder_path, subf)))
                                found = True
                                break
                        
                        # If no Complete file, take first .md file
                        if not found:
                            for subf in os.listdir(folder_path):
                                if subf.endswith('.md') and not subf.startswith('.'):
                                    section_files.append((num, os.path.join(folder_path, subf)))
                                    break
            except (ValueError, IndexError, TypeError):
                continue
    
    section_files.sort(key=lambda x: x[0])
    
    if not section_files:
        print(f"⚠️ No sections or chapters found to combine in {output_dir}")
        # Debug list dir
        print(f"   Contents: {os.listdir(output_dir)}")
        return None
    
    # Add each generated section/chapter as a top-level unit in the PDF
    print(f"\n   Found {len(section_files)} sections to combine:")
    
    for section_num, filepath in section_files:
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            
            if not content.strip():
                print(f"   ⚠️ Section {section_num} is empty, skipping...")
                continue
            
            # Extract title from content
            lines = content.strip().split('\n')
            section_title = f"Section {section_num}"
            
            # Try to find a good title
            for line in lines:
                line_stripped = line.strip()
                # Look for heading with section number
                if '## ' in line_stripped and 'Section' in line_stripped:
                    section_title = line_stripped.replace('##', '').replace('**', '').strip()
                    if ':' in section_title:
                        section_title = section_title.split(':', 1)[1].strip()
                    break
                elif line_stripped.startswith('# ') and 'Section' not in line_stripped:
                    section_title = line_stripped[2:].strip()
                    break
            
            formatter.add_chapter_from_markdown(
                number=section_num,
                title=section_title,
                markdown_content=content
            )
            print(f"   ✅ Section {section_num}: {section_title[:50]}...")
        
        except Exception as e:
            print(f"   ❌ Error reading Section {section_num}: {e}")
            continue
    
    # Generate PDF
    if not section_files:
        print(f"❌ No sections found to generate PDF")
        return None
    
    pdf_filename = f"{title.replace(' ', '_')}.pdf"
    
    try:
        pdf_path = formatter.generate_pdf(pdf_filename)
        
        if pdf_path and os.path.exists(pdf_path):
            file_size = os.path.getsize(pdf_path) / (1024 * 1024)
            print(f"\n✅ Professional PDF generated!")
            print(f"   📄 {pdf_path}")
            print(f"   💾 Size: {file_size:.2f} MB")
            return pdf_path
        else:
            print(f"❌ PDF generation failed: output file not created")
            return None
    
    except Exception as e:
        print(f"❌ PDF generation error: {e}")
        import traceback
        traceback.print_exc()
        return None
        print(f"   📊 Size: {file_size:.1f} MB")
        print(f"   📖 Sections: {len(section_files)}")
        return pdf_path
    else:
        print("❌ PDF generation failed")
        return None
