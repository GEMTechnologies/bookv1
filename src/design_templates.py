"""
Design Templates for Professional Book Generation
Provides multiple design themes for books
"""

from dataclasses import dataclass
from typing import Dict, Optional

@dataclass
class DesignTemplate:
    """Design template with colors and styling"""
    name: str
    description: str
    primary_color: str
    secondary_color: str
    accent_color: str
    background_color: str
    text_color: str
    heading_color: str
    border_color: str
    
    @property
    def color_scheme(self) -> Dict[str, str]:
        return {
            'primary': self.primary_color,
            'secondary': self.secondary_color,
            'accent': self.accent_color,
            'background': self.background_color,
            'text': self.text_color,
            'heading': self.heading_color,
            'border': self.border_color,
        }

    def get_css(self) -> str:
        """Generate CSS variables for this design template."""
        return f"""
        :root {{
            --primary-color: {self.primary_color};
            --secondary-color: {self.secondary_color};
            --accent-color: {self.accent_color};
            --background-color: {self.background_color};
            --text-color: {self.text_color};
            --heading-color: {self.heading_color};
            --border-color: {self.border_color};
        }}
        """


# Professional Design Templates
MODERN_BOLD = DesignTemplate(
    name="Modern Bold",
    description="Contemporary design with deep blues and strong contrast",
    primary_color="#1a3a52",
    secondary_color="#3182ce",
    accent_color="#ff9900",
    background_color="#f8f9fa",
    text_color="#2d3748",
    heading_color="#0f2342",
    border_color="#3182ce"
)

CORPORATE_BLUE = DesignTemplate(
    name="Corporate Blue",
    description="Professional business design with navy tones",
    primary_color="#003366",
    secondary_color="#0066cc",
    accent_color="#ff6600",
    background_color="#f0f4f8",
    text_color="#1a1a1a",
    heading_color="#003366",
    border_color="#0066cc"
)

ELEGANT_MINIMALIST = DesignTemplate(
    name="Elegant Minimalist",
    description="Clean, sophisticated design with muted colors",
    primary_color="#2c2c2c",
    secondary_color="#666666",
    accent_color="#e74c3c",
    background_color="#ffffff",
    text_color="#333333",
    heading_color="#000000",
    border_color="#cccccc"
)

CREATIVE_COLORFUL = DesignTemplate(
    name="Creative Colorful",
    description="Vibrant, engaging design for creative works",
    primary_color="#2c3e50",
    secondary_color="#3498db",
    accent_color="#e74c3c",
    background_color="#ecf0f1",
    text_color="#2c3e50",
    heading_color="#1a5276",
    border_color="#3498db"
)

ACADEMIC_PROFESSIONAL = DesignTemplate(
    name="Academic Professional",
    description="Traditional design suited for academic works",
    primary_color="#1a1a1a",
    secondary_color="#404040",
    accent_color="#2980b9",
    background_color="#fafafa",
    text_color="#2c2c2c",
    heading_color="#000000",
    border_color="#404040"
)

TECH_FORWARD = DesignTemplate(
    name="Tech Forward",
    description="Modern tech-inspired design with bright accents",
    primary_color="#111827",
    secondary_color="#1f2937",
    accent_color="#06b6d4",
    background_color="#f9fafb",
    text_color="#374151",
    heading_color="#0f172a",
    border_color="#06b6d4"
)


class DesignLibrary:
    """Library of available design templates"""
    
    def __init__(self):
        self.templates = {
            'modern-bold': MODERN_BOLD,
            'corporate-blue': CORPORATE_BLUE,
            'elegant-minimalist': ELEGANT_MINIMALIST,
            'creative-colorful': CREATIVE_COLORFUL,
            'academic-professional': ACADEMIC_PROFESSIONAL,
            'tech-forward': TECH_FORWARD,
        }
        self.default_template = MODERN_BOLD
    
    def get_template(self, name: str) -> Optional[DesignTemplate]:
        """Get template by name"""
        return self.templates.get(name.lower()) or self.templates.get(name.replace('_', '-').lower())
    
    def list_templates(self) -> Dict[str, str]:
        """List all available templates"""
        return {key: val.name for key, val in self.templates.items()}
    
    def get_all_templates(self) -> list:
        """Get all templates"""
        return list(self.templates.values())
    
    def get_default(self) -> DesignTemplate:
        """Get default template"""
        return self.default_template


# Global design library instance
design_library = DesignLibrary()
