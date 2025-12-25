
import os
import re
import random
from typing import Optional
from src.web_image_service import WebImageService
from src.stability_image_generator import StabilityImageGenerator
from src.replicate_image_generator import ReplicateImageGenerator
from src.ascii_diagram_generator import ASCIIDiagramGenerator

class ContextAwareImageService:
    """
    Service that uses Stability AI, Replicate, or Web Sources to generate/fetch images.
    Logic: Route [DIAGRAM:] to Python (perfect spelling) and [IMAGE:] to AI (illustrations).
    """
    def __init__(self, low_cost_mode: bool = True):
        self.stability_key = os.getenv("STABILITY_API_KEY")
        self.replicate_key = os.getenv("REPLICATE_API_TOKEN")
        
        self.output_dir = "output/generated_images"
        os.makedirs(self.output_dir, exist_ok=True)
        
        # System is now permanently in low-cost mode
        self.low_cost_mode = True
        
        # Initialize generators
        self.stability_generator = None
        if self.stability_key:
            self.stability_generator = StabilityImageGenerator(api_key=self.stability_key, cache_dir=self.output_dir)
            
        self.replicate_generator = None
        if self.replicate_key:
            self.replicate_generator = ReplicateImageGenerator(api_key=self.replicate_key, cache_dir=self.output_dir)

        self.web_service = WebImageService(output_dir=self.output_dir)
        self.ascii_generator = ASCIIDiagramGenerator(output_dir=self.output_dir)
        
        print(f"      💰 Image Service active (Python Frameworks + Stability/Replicate)")

    def get_image_for_context(self, description: str, context: str = "", ascii_blueprint: str = "") -> Optional[str]:
        """
        Get an image. 
        Logic: 
        - [DIAGRAM:] tags go to Python (ASCIIDiagramGenerator) for perfect text.
        - [IMAGE:] tags go to AI (Stability/Replicate) for visual illustrations.
        """
        # Clean description
        is_explicit_diagram = "[DIAGRAM:" in description or "[FRAMEWORK:" in description
        
        # FIXED: Strict metadata stripping to avoid "A professional academic..." Text Leakage
        clean_desc = re.sub(r'\[.*?\]', '', description).strip()
        # Remove common prompt engineering prefixes
        clean_desc = re.sub(
            r'^(A professional|An academic|A simplified|A detailed|A flowchart|A diagram|An illustration|Image showing|Figure showing).*?:\s*', 
            '', 
            clean_desc, 
            flags=re.IGNORECASE
        )
        
        desc_lower = clean_desc.lower()
        
        is_logical_diagram = ascii_blueprint or any(x in desc_lower for x in [
            'cycle', 'flow', 'framework', 'process', 'model', 'overlap', 'venn', 
            'hierarchy', 'pyramid', 'matrix', 'quadrant', 'illustration', 'framework',
            'structure', 'integration', 'system', 'evolution', 'sequence'
        ])
        
        image_path = None
        
        # 1. Spelling-Safe Python Routing (Prioritize for Diagrams)
        if is_explicit_diagram or is_logical_diagram:
            print(f"      📝 Routing to Python-Renderer for Perfect Spelling: {clean_desc[:40]}...")
            # We prefer logic-based Python rendering to avoid AI spelling errors
            image_path = self.ascii_generator.generate_from_ascii(clean_desc)
            if image_path:
                return image_path
                
        # 2. Entity Routing (Wikipedia)
        is_entity = any(x in desc_lower for x in ['map', 'history', 'war', 'president', 'sudan', 'region', 'treaty', 'agreement', 'university', 'minister'])
        if not image_path and is_entity:
            image_path = self.web_service.get_wikipedia_image(clean_desc)
            
        # 3. Illustration Routing (AI)
        if not image_path:
            print(f"      🎨 Routing to AI for visual illustration: {clean_desc[:40]}...")
            image_path = self._generate_low_cost_image(clean_desc, context)
            
        return image_path

    def _generate_low_cost_image(self, description: str, context: str) -> Optional[str]:
        """Try generating with one of the cheaper alternatives."""
        full_prompt = self._build_style_prompt(description, context)
        
        # Try Stability first (more robust for diagrams)
        if self.stability_generator:
            img = self.stability_generator.generate_image(full_prompt)
            if img: return img.local_path
            
        # Try Replicate second
        if self.replicate_generator:
            img = self.replicate_generator.generate_image(full_prompt)
            if img: return img.local_path
            
        return None

    def _build_style_prompt(self, description: str, context: str) -> str:
        """Centralized style prompt logic to ensure consistency across providers."""
        desc_lower = description.lower()
        
        # Branch style based on content type
        if any(x in desc_lower for x in ['diagram', 'flow', 'cycle', 'model', 'framework']):
            # Academic/Flat style for logical structures
            style_prompt = (
                "Minimalist flat 2D vector diagram. Pure white background only (hex #FFFFFF). "
                "Professional academic color palette. No 3D effects, no shadows, no realistic people. "
                "Plain flat design, orthographic view, clear vector art."
            )
        else:
            # Illustration style for people, scenery, culture
            style_prompt = (
                "Professional cinematic educational illustration. High resolution, vibrant colors. "
                "Realistic but artistic style. Clear focus on the subject. "
                "No text, no watermarks, no blurry faces. Studio lighting, sharp detail."
            )
        
        if context:
            return f"{description}. {style_prompt}. Context: {context}"
        return f"{description}. {style_prompt}."


