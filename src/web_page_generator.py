"""
Web Page Generator - Creates beautiful responsive HTML pages with intelligent section designs
"""

import os
import json
from typing import List, Dict
from datetime import datetime


class WebPageGenerator:
    """Generates professional HTML web pages with intelligent section-level designs"""
    
    def __init__(self, output_dir: str = 'output/web'):
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
    
    def generate_page(self, title: str, chapters: List[Dict], metadata: Dict = None) -> str:
        """
        Generate a complete HTML web page from chapters and sections.
        
        Args:
            title: Page title
            chapters: List of chapter dicts with content
            metadata: Optional metadata dict
        
        Returns:
            Path to generated HTML file
        """
        metadata = metadata or {}
        
        # Build HTML
        html = self._build_html_structure(title, chapters, metadata)
        
        # Save file
        safe_title = "".join(c for c in title if c.isalnum() or c in " -_").strip()
        safe_title = safe_title.replace(" ", "_")
        filename = f"{safe_title}.html"
        filepath = os.path.join(self.output_dir, filename)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(html)
        
        print(f"✅ Web page generated: {filepath}")
        return filepath
    
    def _build_html_structure(self, title: str, chapters: List[Dict], metadata: Dict) -> str:
        """Build complete HTML document structure"""
        
        html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <style>
        {self._generate_base_css()}
    </style>
    <script>
        {self._generate_navigation_js()}
    </script>
</head>
<body>
    {self._generate_header(title, metadata)}
    
    <div class="container">
        <div class="sidebar-nav">
            {self._generate_sidebar_navigation(chapters)}
        </div>
        
        <main class="content">
            {self._generate_chapters_html(chapters)}
        </main>
    </div>
    
    {self._generate_footer()}
</body>
</html>"""
        
        return html
    
    def _generate_base_css(self) -> str:
        """Generate base CSS for all pages"""
        css = """
/* Reset and Base Styles */
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    line-height: 1.6;
    color: #333;
    background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
    min-height: 100vh;
}

/* Header */
.page-header {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: white;
    padding: 40px 20px;
    text-align: center;
    box-shadow: 0 2px 10px rgba(0,0,0,0.1);
}

.page-header h1 {
    font-size: 2.5em;
    margin-bottom: 10px;
    text-shadow: 2px 2px 4px rgba(0,0,0,0.2);
}

.page-header p {
    font-size: 1.1em;
    opacity: 0.95;
}

/* Main Container */
.container {
    display: flex;
    max-width: 1400px;
    margin: 20px auto;
    gap: 20px;
    padding: 0 20px;
}

/* Sidebar Navigation */
.sidebar-nav {
    width: 280px;
    position: sticky;
    top: 20px;
    height: fit-content;
    background: white;
    border-radius: 8px;
    box-shadow: 0 2px 8px rgba(0,0,0,0.1);
    overflow-y: auto;
    max-height: 80vh;
}

.sidebar-nav ul {
    list-style: none;
    padding: 0;
}

.sidebar-nav > ul > li {
    border-bottom: 1px solid #eee;
}

.sidebar-nav a {
    display: block;
    padding: 12px 20px;
    color: #333;
    text-decoration: none;
    transition: all 0.3s ease;
}

.sidebar-nav > ul > li > a {
    font-weight: 600;
    color: #667eea;
}

.sidebar-nav > ul > li > a:hover {
    background: #f0f0f0;
    padding-left: 25px;
}

.sidebar-nav ul ul {
    background: #f9f9f9;
    display: none;
}

.sidebar-nav ul ul.active {
    display: block;
}

.sidebar-nav ul ul li a {
    padding: 8px 20px 8px 40px;
    font-size: 0.9em;
    color: #666;
}

.sidebar-nav ul ul li a:hover {
    color: #667eea;
    padding-left: 45px;
}

/* Main Content */
main.content {
    flex: 1;
}

/* Chapter Styles */
.chapter {
    background: white;
    border-radius: 8px;
    margin-bottom: 30px;
    overflow: hidden;
    box-shadow: 0 2px 8px rgba(0,0,0,0.1);
}

.chapter-header {
    padding: 30px;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: white;
}

.chapter-header h1 {
    font-size: 2em;
    margin-bottom: 10px;
}

/* Section Styles */
.section {
    padding: 30px;
    border-left: 5px solid #667eea;
    margin: 20px 0;
    background: linear-gradient(to right, rgba(102,126,234,0.05) 0%, transparent 100%);
}

.section.business {
    border-left-color: #003366;
    background: linear-gradient(to right, rgba(0,51,102,0.05) 0%, transparent 100%);
}

.section.business h2 {
    color: #003366;
    border-bottom: 2px solid #ff9900;
}

.section.technical {
    border-left-color: #1a3a52;
    background: linear-gradient(to right, rgba(26,58,82,0.05) 0%, transparent 100%);
}

.section.technical h2 {
    color: #1a3a52;
    border-bottom: 2px solid #ff9900;
}

.section.academic {
    border-left-color: #2c2c2c;
    background: linear-gradient(to right, rgba(44,44,44,0.05) 0%, transparent 100%);
}

.section.academic h2 {
    color: #2c2c2c;
    border-bottom: 2px solid #ff9900;
    font-family: Georgia, serif;
}

.section.creative {
    border-left-color: #2c3e50;
    background: linear-gradient(to right, rgba(44,62,80,0.05) 0%, transparent 100%);
}

.section.creative h2 {
    color: #2c3e50;
    border-bottom: 3px solid #e74c3c;
}

.section h2 {
    padding-bottom: 10px;
    margin-bottom: 15px;
    font-size: 1.8em;
}

.section h3 {
    font-size: 1.4em;
    margin: 20px 0 10px 0;
    color: #555;
}

.section p {
    margin-bottom: 15px;
    line-height: 1.8;
}

.subsection {
    background: #f9f9f9;
    padding: 15px;
    border-radius: 5px;
    margin: 15px 0;
}

/* Footer */
footer {
    background: #2c3e50;
    color: white;
    text-align: center;
    padding: 30px;
    margin-top: 50px;
}

footer a {
    color: #667eea;
    text-decoration: none;
}

/* Responsive */
@media (max-width: 1024px) {
    .container {
        flex-direction: column;
    }
    
    .sidebar-nav {
        width: 100%;
        position: relative;
        top: 0;
        max-height: none;
    }
    
    .page-header h1 {
        font-size: 1.8em;
    }
    
    .chapter-header h1 {
        font-size: 1.4em;
    }
}

@media (max-width: 768px) {
    .page-header {
        padding: 20px 10px;
    }
    
    .container {
        padding: 0 10px;
        gap: 10px;
    }
    
    .section {
        padding: 15px;
        margin: 10px 0;
    }
    
    .sidebar-nav a {
        padding: 8px 15px;
    }
}
"""
        return css
    
    def _generate_navigation_js(self) -> str:
        """Generate JavaScript for interactive navigation"""
        js = """
function toggleSection(id) {
    const section = document.getElementById(id);
    if (section) {
        section.classList.toggle('active');
    }
}

function scrollToSection(id) {
    const element = document.getElementById(id);
    if (element) {
        element.scrollIntoView({ behavior: 'smooth' });
        // Highlight the section briefly
        element.style.backgroundColor = 'rgba(102, 126, 234, 0.1)';
        setTimeout(() => {
            element.style.backgroundColor = '';
        }, 2000);
    }
}

// Smooth scrolling for all internal links
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function(e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({ behavior: 'smooth' });
        }
    });
});

// Track scroll position and highlight current section in nav
window.addEventListener('scroll', () => {
    let current = '';
    const sections = document.querySelectorAll('.section');
    
    sections.forEach(section => {
        const sectionTop = section.offsetTop;
        if (scrollY >= sectionTop - 200) {
            current = section.getAttribute('id');
        }
    });
    
    document.querySelectorAll('.sidebar-nav a').forEach(link => {
        link.classList.remove('active');
        if (link.getAttribute('href').slice(1) === current) {
            link.classList.add('active');
        }
    });
});
"""
        return js
    
    def _generate_header(self, title: str, metadata: Dict) -> str:
        """Generate page header HTML"""
        author = metadata.get('author', 'Unknown Author')
        date = datetime.now().strftime("%B %d, %Y")
        
        return f"""<header class="page-header">
    <h1>{title}</h1>
    <p>By {author} | Generated {date}</p>
</header>"""
    
    def _generate_sidebar_navigation(self, chapters: List[Dict]) -> str:
        """Generate sidebar navigation HTML"""
        nav_html = "<ul>\n"
        
        for chapter in chapters:
            chapter_id = f"chapter-{chapter.get('number', 1)}"
            title = chapter.get('title', 'Chapter')
            
            nav_html += f"""    <li>
        <a href="#{chapter_id}" onclick="scrollToSection('{chapter_id}')">{title}</a>"""
            
            # Add sections
            sections = chapter.get('sections', [])
            if sections:
                nav_html += "\n        <ul>\n"
                for section in sections:
                    section_id = section.get('id', '')
                    section_title = section.get('title', 'Section')
                    nav_html += f"""            <li><a href="#{section_id}" onclick="scrollToSection('{section_id}')">{section_title}</a></li>\n"""
                nav_html += "        </ul>\n"
            
            nav_html += "    </li>\n"
        
        nav_html += "</ul>"
        return nav_html
    
    def _generate_chapters_html(self, chapters: List[Dict]) -> str:
        """Generate chapter and section content HTML"""
        chapters_html = ""
        
        for chapter in chapters:
            chapter_num = chapter.get('number', 1)
            chapter_title = chapter.get('title', 'Chapter')
            chapter_id = f"chapter-{chapter_num}"
            
            # Chapter header
            chapters_html += f"""<section class="chapter" id="{chapter_id}">
    <div class="chapter-header">
        <h1>Chapter {chapter_num}: {chapter_title}</h1>
    </div>
    <div class="chapter-content">
"""
            
            # Sections
            sections = chapter.get('sections', [])
            for section in sections:
                section_id = section.get('id', '')
                section_title = section.get('title', 'Section')
                section_type = section.get('type', 'general')
                section_content = section.get('content', '')
                
                chapters_html += f"""        <section class="section {section_type}" id="{section_id}">
            <h2>{section_title}</h2>
            <div class="section-content">
{self._format_content(section_content)}
            </div>
        </section>
"""
            
            chapters_html += """    </div>
</section>
"""
        
        return chapters_html
    
    def _format_content(self, content: str) -> str:
        """Format markdown-like content to HTML"""
        # Simple markdown to HTML conversion
        lines = content.split('\n')
        formatted = []
        
        for line in lines:
            line = line.strip()
            if not line:
                continue
            
            if line.startswith('### '):
                formatted.append(f"<h3>{line[4:].strip()}</h3>")
            elif line.startswith('**') and line.endswith('**'):
                formatted.append(f"<strong>{line[2:-2]}</strong>")
            elif line.startswith('- '):
                formatted.append(f"<li>{line[2:].strip()}</li>")
            else:
                formatted.append(f"<p>{line}</p>")
        
        return "\n                ".join(formatted)
    
    def _generate_footer(self) -> str:
        """Generate page footer HTML"""
        return f"""<footer>
    <p>&copy; {datetime.now().year} Intelligent Content Generation System | All Rights Reserved</p>
    <p><a href="#">Back to Top</a></p>
</footer>"""


class WebPageBuilder:
    """High-level builder for creating complete web books"""
    
    def __init__(self, output_dir: str = 'output/web'):
        self.generator = WebPageGenerator(output_dir)
        self.chapters = []
    
    def add_chapter(self, number: int, title: str, sections: List[Dict]) -> None:
        """Add a chapter with sections"""
        chapter = {
            'number': number,
            'title': title,
            'sections': sections
        }
        self.chapters.append(chapter)
    
    def build(self, page_title: str, author: str = "System") -> str:
        """Build the complete web page"""
        metadata = {'author': author}
        return self.generator.generate_page(page_title, self.chapters, metadata)


# Global instances
web_generator = WebPageGenerator()
web_page_builder = WebPageBuilder()
