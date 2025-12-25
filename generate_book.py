#!/usr/bin/env python3
"""
Full Book Batch Generator
=========================
Generates a complete multi-chapter textbook with parallel section processing.

Usage:
    python3 generate_book.py                    # Interactive mode
    python3 generate_book.py --syllabus FILE    # From syllabus file
    python3 generate_book.py --max-pages 600    # Set page target

Features:
- Parses multi-chapter syllabus
- Generates chapters sequentially, sections in parallel
- Configurable pages-per-section target
- Resume support for interrupted generation
- Combined output (MD, DOCX, PDF)
"""

import os
import sys
import re
import time
import argparse
from typing import List, Dict, Tuple
from dataclasses import dataclass
from concurrent.futures import ThreadPoolExecutor, as_completed

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Constants
WORDS_PER_PAGE = 300  # Standard academic page
DEFAULT_MAX_PAGES = 600
DEFAULT_WORKERS = 2

# Email notification helper
def send_notification(file_path: str, item_type: str, item_title: str) -> bool:
    """Send email notification if configured.
    
    Args:
        file_path: Path to the completed file to attach
        item_type: 'chapter' or 'book'
        item_title: Title of the chapter or book
    
    Returns:
        True if notification sent, False otherwise
    """
    try:
        from src.auto_notifier import AutoNotifier, load_notification_config
        
        config = load_notification_config()
        if not config or not config.get('email_enabled'):
            return False
        
        notifier = AutoNotifier(config)
        notifier.notify_section_complete(file_path, item_type, item_title)
        return True
    except Exception as e:
        print(f"   ⚠️ Email notification failed: {e}")
        return False


@dataclass
class Section:
    """Represents a section within a chapter."""
    number: int
    title: str
    target_words: int = 1800


@dataclass 
class Chapter:
    """Represents a chapter with its sections."""
    number: int
    title: str
    sections: List[Section]


@dataclass
class BookOutline:
    """Complete book outline."""
    title: str
    chapters: List[Chapter]
    target_pages: int = 600
    context: str = "general academic"
    
    @property
    def total_sections(self) -> int:
        return sum(len(ch.sections) for ch in self.chapters)
    
    @property
    def pages_per_section(self) -> float:
        if self.total_sections == 0:
            return 0
        return self.target_pages / self.total_sections
    
    @property
    def words_per_section(self) -> int:
        return int(self.pages_per_section * WORDS_PER_PAGE)


def parse_syllabus_text(text: str) -> BookOutline:
    """Parse multi-chapter syllabus text into BookOutline structure."""
    lines = text.strip().split('\n')
    
    # Extract book title (first non-empty line or line with ":")
    book_title = "Untitled Book"
    for line in lines:
        line = line.strip()
        if line and not line.startswith('Chapter') and ':' in line:
            book_title = line.split(':')[0].strip()
            break
        elif line and not line.startswith(('#', '-', '*', '1', '2', '3', '4', '5', '6', '7', '8', '9', '0')):
            book_title = line
            break
    
    chapters = []
    current_chapter = None
    section_num = 0
    
    for line in lines:
        line = line.strip()
        if not line:
            continue
        
        # Detect chapter headers
        chapter_match = re.match(r'^(?:Chapter\s+)?(\d+)[\s:\.]+(.+)$', line, re.IGNORECASE)
        if chapter_match and 'chapter' in line.lower():
            if current_chapter:
                chapters.append(current_chapter)
            chapter_num = int(chapter_match.group(1))
            chapter_title = chapter_match.group(2).strip()
            current_chapter = Chapter(
                number=chapter_num,
                title=chapter_title,
                sections=[]
            )
            section_num = 0
            continue
        
        # Detect section items (numbered lines under a chapter)
        section_match = re.match(r'^(\d+)[\.\)]\s*(.+)$', line)
        if section_match and current_chapter:
            section_num += 1
            section_title = section_match.group(2).strip()
            current_chapter.sections.append(Section(
                number=section_num,
                title=section_title
            ))
    
    # Don't forget the last chapter
    if current_chapter:
        chapters.append(current_chapter)
    
    return BookOutline(title=book_title, chapters=chapters)


def parse_syllabus_file(filepath: str) -> BookOutline:
    """Parse syllabus from file."""
    with open(filepath, 'r', encoding='utf-8') as f:
        return parse_syllabus_text(f.read())


def display_outline_summary(outline: BookOutline):
    """Display parsed outline summary."""
    print("\n" + "=" * 70)
    print("📚 BOOK OUTLINE SUMMARY")
    print("=" * 70)
    print(f"\nTitle: {outline.title}")
    print(f"Chapters: {len(outline.chapters)}")
    print(f"Total Sections: {outline.total_sections}")
    print(f"\nTarget Pages: {outline.target_pages}")
    print(f"Pages per Section: {outline.pages_per_section:.1f}")
    print(f"Words per Section: {outline.words_per_section:,}")
    
    print("\n" + "-" * 70)
    print("CHAPTER BREAKDOWN:")
    print("-" * 70)
    
    for chapter in outline.chapters:
        print(f"\n  Chapter {chapter.number}: {chapter.title}")
        print(f"    Sections: {len(chapter.sections)}")
        for section in chapter.sections[:3]:  # Show first 3
            print(f"      {section.number}. {section.title[:50]}{'...' if len(section.title) > 50 else ''}")
        if len(chapter.sections) > 3:
            print(f"      ... and {len(chapter.sections) - 3} more")
    
    print("\n" + "=" * 70)


def generate_section_content(generator, chapter: Chapter, section: Section, 
                             context: str, chapter_num: int) -> Tuple[int, str, int]:
    """Generate content for a single section. Returns (section_num, content, word_count)."""
    from src.textbook_planner import expand_section_to_topics, expand_topic_to_subsections
    from src.textbook_writer import write_section_introduction, write_subsection, write_section_summary
    
    content_parts = []
    total_words = 0
    
    # Section header
    content_parts.append(f"## {chapter_num}.{section.number} {section.title}\n")
    
    try:
        # Expand to topics - LIMIT to 1-2 topics max for shorter content
        topics = expand_section_to_topics(generator, section.title)
        
        # Strict limit: 1-2 topics only (aim for ~1800 words)
        max_topics = min(2, max(1, section.target_words // 900))
        topics = topics[:max_topics]
        
        # Write brief introduction
        intro = write_section_introduction(generator, section.title)
        content_parts.append(intro + "\n\n")
        total_words += len(intro.split())
        
        # Write subsections - LIMIT heavily
        words_per_topic = (section.target_words - total_words) // len(topics)
        
        for topic_idx, topic in enumerate(topics, 1):
            content_parts.append(f"### {chapter_num}.{section.number}.{topic_idx} {topic.title}\n\n")
            
            # Get only 1 subsection per topic to keep content short
            subsections = expand_topic_to_subsections(generator, section.title, topic)
            subsections = subsections[:1]  # MAX 1 subsection per topic
            
            for sub_idx, subsection in enumerate(subsections, 1):
                # Target ~400-500 words per subsection
                subsection_target = min(450, words_per_topic)
                
                if total_words >= section.target_words * 0.85:
                    break  # Stop early if near target
                
                sub_content = write_subsection(
                    generator,
                    section.title,
                    topic.title,
                    subsection,
                    target_words=subsection_target
                )
                
                content_parts.append(f"#### {chapter_num}.{section.number}.{topic_idx}.{sub_idx} {subsection}\n\n")
                content_parts.append(sub_content + "\n\n")
                total_words += len(sub_content.split())
            
            if total_words >= section.target_words * 0.85:
                break
        
        # Write brief summary
        summary = write_section_summary(generator, section.title, topics)
        content_parts.append("### Summary\n\n")
        content_parts.append(summary + "\n\n")
        total_words += len(summary.split())
        
    except Exception as e:
        content_parts.append(f"\n*[Error generating section: {e}]*\n\n")
    
    return section.number, '\n'.join(content_parts), total_words


def generate_chapter(generator, chapter: Chapter, outline: BookOutline, 
                     output_dir: str, workers: int = 2) -> str:
    """Generate a complete chapter with parallel section processing."""
    # Use generate_chapter_from_outline for non-interactive, outline-driven generation
    import importlib.util
    import_path = os.path.join(os.path.dirname(__file__), 'generate.py')
    spec = importlib.util.spec_from_file_location('generate', import_path)
    generate_mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(generate_mod)

    chapter_dir = os.path.join(output_dir, f"Chapter_{chapter.number}")
    os.makedirs(chapter_dir, exist_ok=True)
    chapter_file = os.path.join(chapter_dir, f"Chapter_{chapter.number}_{chapter.title.replace(' ', '_')[:30]}.md")

    # Prepare list of section titles
    section_titles = [section.title for section in chapter.sections]

    # Call generate_chapter_from_outline for this chapter
    generate_mod.generate_chapter_from_outline(
        generator,
        chapter.title,
        outline.words_per_section * len(chapter.sections),
        outline.context,
        chapter_file,
        section_titles
    )

    print(f"   📄 Saved: {chapter_file}")
    return chapter_file


def combine_book(outline: BookOutline, output_dir: str) -> str:
    """Combine all chapter files into a single book."""
    combined_file = os.path.join(output_dir, f"{outline.title.replace(' ', '_')[:50]}_Complete.md")
    
    print("\n📚 Combining all chapters...")
    
    total_words = 0
    
    with open(combined_file, 'w', encoding='utf-8') as outfile:
        # Book header
        outfile.write(f"# {outline.title}\n\n")
        outfile.write(f"**Author:** ABRAHAM KUOL NYUON & ROBERT MAYOM DENG\n\n")
        outfile.write(f"**Publisher:** Parj Africa Publishers Ltd\n\n")
        outfile.write("---\n\n")
        
        # Table of contents
        outfile.write("## Table of Contents\n\n")
        for chapter in outline.chapters:
            outfile.write(f"**Chapter {chapter.number}: {chapter.title}**\n\n")
            for section in chapter.sections:
                outfile.write(f"  {chapter.number}.{section.number} {section.title}\n\n")
        outfile.write("\n---\n\n")
        
        # Include each chapter
        for chapter in outline.chapters:
            chapter_dir = os.path.join(output_dir, f"Chapter_{chapter.number}")
            chapter_files = [f for f in os.listdir(chapter_dir) if f.endswith('.md')]
            
            for cf in chapter_files:
                chapter_file = os.path.join(chapter_dir, cf)
                with open(chapter_file, 'r', encoding='utf-8') as infile:
                    content = infile.read()
                    total_words += len(content.split())
                    outfile.write(content + "\n\n")
                    outfile.write("---\n\n")
    
    print(f"✅ Combined book: {combined_file}")
    print(f"   Total words: {total_words:,}")
    print(f"   Estimated pages: {total_words // WORDS_PER_PAGE}")
    
    return combined_file


def generate_full_book(outline: BookOutline, output_dir: str = "output", 
                       workers: int = 2) -> str:
    """Generate the complete book."""
    from src.config import Config
    from src.generator import get_generator
    
    # Setup
    config = Config()
    generator = get_generator(config)
    
    # Create book output directory
    book_dir = os.path.join(output_dir, outline.title.replace(' ', '_')[:50])
    os.makedirs(book_dir, exist_ok=True)
    
    print("\n" + "=" * 70)
    print("🚀 STARTING FULL BOOK GENERATION")
    print("=" * 70)
    print(f"\nBook: {outline.title}")
    print(f"Chapters: {len(outline.chapters)}")
    print(f"Total Sections: {outline.total_sections}")
    print(f"Target: {outline.target_pages} pages ({outline.words_per_section} words/section)")
    print(f"Output: {book_dir}")
    print(f"Workers: {workers} parallel sections")
    print("\n" + "=" * 70)
    
    start_time = time.time()
    
    # Generate each chapter
    chapter_files = []
    for chapter in outline.chapters:
        chapter_file = generate_chapter(generator, chapter, outline, book_dir, workers)
        chapter_files.append(chapter_file)
    
    # Combine into single book
    combined_file = combine_book(outline, book_dir)
    
    # Convert combined to DOCX
    try:
        from src.docx_generator import auto_convert_to_docx
        auto_convert_to_docx(combined_file)
        print(f"✅ Combined DOCX created")
    except Exception as e:
        print(f"⚠️  DOCX conversion failed: {e}")
    
    # Generate professional PDF
    try:
        from src.export_manager import export_to_professional_pdf
        
        print("\n📚 Generating professional PDF...")
        pdf_path = export_to_professional_pdf(
            output_dir=book_dir,
            title=outline.title,
            author="ABRAHAM KUOL NYUON & ROBERT MAYOM DENG",
            subtitle=f"{len(outline.chapters)} Chapters | {outline.total_sections} Sections",
            use_images=True,
            use_diagrams=True
        )
        
        if pdf_path and os.path.exists(pdf_path):
            file_size = os.path.getsize(pdf_path) / 1024 / 1024
            print(f"✅ Professional PDF: {pdf_path} ({file_size:.1f} MB)")
    except Exception as e:
        print(f"⚠️  PDF generation failed: {e}")
    
    # Summary
    elapsed = time.time() - start_time
    hours, remainder = divmod(elapsed, 3600)
    minutes, seconds = divmod(remainder, 60)
    
    print("\n" + "=" * 70)
    print("✅ BOOK GENERATION COMPLETE!")
    print("=" * 70)
    print(f"\n⏱️  Total time: {int(hours)}h {int(minutes)}m {int(seconds)}s")
    print(f"📁 Output directory: {book_dir}")
    print(f"\nGenerated files:")
    print(f"  📄 Combined MD: {combined_file}")
    print(f"  📄 Individual chapter files in {book_dir}/Chapter_*/")
    
    # Send final email notification with complete book
    print("\n📧 Sending completion notification...")
    if send_notification(combined_file, "Complete Book", outline.title):
        print("   ✅ Email sent with complete book attached")
    else:
        print("   ℹ️  Email notifications not configured (run: python3 -m src.auto_notifier)")
    
    print("\n" + "=" * 70)
    
    return combined_file


def interactive_mode():
    """Interactive mode for book generation."""
    print("\n" + "=" * 70)
    print("📚 FULL BOOK BATCH GENERATOR")
    print("=" * 70)
    
    # Get book title
    print("\nEnter your book title:")
    book_title = input("> ").strip()
    if not book_title:
        book_title = "Untitled Book"
    
    # Get context
    print("\nEnter context (e.g., 'African academic context', press Enter for default):")
    context = input("> ").strip()
    if not context:
        context = "general academic"
    
    # Get target pages
    print("\nTarget total pages (default: 600):")
    pages_input = input("> ").strip()
    try:
        target_pages = int(pages_input) if pages_input else DEFAULT_MAX_PAGES
    except ValueError:
        target_pages = DEFAULT_MAX_PAGES
    
    # Get syllabus
    print("\n" + "-" * 70)
    print("Paste your complete syllabus/outline below.")
    print("Format: Chapter headers followed by numbered sections.")
    print("Example:")
    print("  Chapter 1: Introduction")
    print("  1. What is Research")
    print("  2. Types of Research")
    print("  Chapter 2: Literature Review")
    print("  1. Purpose of Literature Review")
    print("  ...")
    print("\nPaste now, then press Ctrl+D (Linux/Mac) or Ctrl+Z+Enter (Windows):")
    print("-" * 70)
    
    lines = []
    try:
        while True:
            line = input()
            lines.append(line)
    except EOFError:
        pass
    
    if not lines:
        print("\n❌ No syllabus provided. Exiting.")
        return
    
    syllabus_text = '\n'.join(lines)
    
    # Parse syllabus
    outline = parse_syllabus_text(syllabus_text)
    outline.title = book_title
    outline.target_pages = target_pages
    outline.context = context
    
    # Display summary
    display_outline_summary(outline)
    
    # Confirm
    print("\nProceed with generation? (y/n):")
    confirm = input("> ").strip().lower()
    if confirm != 'y':
        print("\n❌ Cancelled.")
        return
    
    # Generate!
    generate_full_book(outline)


def main():
    parser = argparse.ArgumentParser(
        description="Generate a complete multi-chapter textbook",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python3 generate_book.py                     # Interactive mode
  python3 generate_book.py --syllabus outline.md --max-pages 600
  python3 generate_book.py --syllabus outline.md --pages-per-section 6
        """
    )
    
    parser.add_argument('--syllabus', '-s', type=str, help='Path to syllabus file')
    parser.add_argument('--max-pages', '-p', type=int, default=DEFAULT_MAX_PAGES,
                        help=f'Maximum total pages (default: {DEFAULT_MAX_PAGES})')
    parser.add_argument('--pages-per-section', type=float, 
                        help='Target pages per section (overrides --max-pages calculation)')
    parser.add_argument('--workers', '-w', type=int, default=DEFAULT_WORKERS,
                        help=f'Number of parallel workers (default: {DEFAULT_WORKERS})')
    parser.add_argument('--output', '-o', type=str, default='output',
                        help='Output directory (default: output)')
    parser.add_argument('--context', '-c', type=str, default='general academic',
                        help='Context for generation (default: general academic)')
    parser.add_argument('--title', '-t', type=str, help='Book title (overrides syllabus)')
    
    args = parser.parse_args()
    
    if args.syllabus:
        # File mode
        if not os.path.exists(args.syllabus):
            print(f"❌ Syllabus file not found: {args.syllabus}")
            sys.exit(1)
        
        outline = parse_syllabus_file(args.syllabus)
        
        if args.title:
            outline.title = args.title
        outline.target_pages = args.max_pages
        outline.context = args.context
        
        # Override with pages-per-section if specified
        if args.pages_per_section:
            # Recalculate max pages based on fixed pages-per-section
            outline.target_pages = int(args.pages_per_section * outline.total_sections)
        
        display_outline_summary(outline)
        
        print("\nProceed with generation? (y/n):")
        confirm = input("> ").strip().lower()
        if confirm != 'y':
            print("\n❌ Cancelled.")
            return
        
        generate_full_book(outline, args.output, args.workers)
    else:
        # Interactive mode
        interactive_mode()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Interrupted by user. Goodbye!")
        sys.exit(0)
