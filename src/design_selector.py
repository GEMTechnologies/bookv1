"""
Design Selector - Intelligently selects design templates based on content
"""

from typing import Dict, List, Optional
from .design_templates import DesignTemplate, design_library

class DesignSelector:
    """Selects appropriate design template based on content analysis"""
    
    def __init__(self):
        self.design_library = design_library
        self.content_type_keywords = {
            'academic': ['research', 'study', 'methodology', 'data', 'analysis', 'theory', 'hypothesis', 'scientific'],
            'business': ['market', 'strategy', 'business', 'competitive', 'revenue', 'profit', 'organization', 'corporate'],
            'technical': ['system', 'architecture', 'technology', 'development', 'engineering', 'infrastructure', 'code', 'technical'],
            'creative': ['creative', 'innovation', 'design', 'artistic', 'visual', 'narrative', 'storytelling', 'imagination'],
        }
    
    def analyze_content(self, text: str) -> Dict[str, float]:
        """Analyze content and return scores for each category"""
        text_lower = text.lower()
        scores = {}
        
        for category, keywords in self.content_type_keywords.items():
            score = sum(1 for keyword in keywords if keyword in text_lower)
            scores[category] = score
        
        return scores
    
    def select_design(self, text: str) -> tuple[DesignTemplate, str]:
        """Select design based on content analysis"""
        scores = self.analyze_content(text)
        
        if not any(scores.values()):
            # No specific match, use default
            return self.design_library.get_default(), 'default'
        
        # Get top category
        top_category = max(scores.items(), key=lambda x: x[1])[0]
        
        # Map categories to designs
        design_map = {
            'academic': 'academic-professional',
            'business': 'corporate-blue',
            'technical': 'tech-forward',
            'creative': 'creative-colorful',
        }
        
        design_key = design_map.get(top_category, 'modern-bold')
        template = self.design_library.get_template(design_key)
        
        return template or self.design_library.get_default(), top_category
    
    def get_design_by_topic(self, topic: str) -> DesignTemplate:
        """Get design based on topic keyword"""
        topic_lower = topic.lower()
        
        if any(word in topic_lower for word in ['business', 'market', 'organization', 'corporate']):
            return self.design_library.get_template('corporate-blue')
        elif any(word in topic_lower for word in ['technical', 'technology', 'system', 'engineering']):
            return self.design_library.get_template('tech-forward')
        elif any(word in topic_lower for word in ['creative', 'design', 'art', 'narrative']):
            return self.design_library.get_template('creative-colorful')
        elif any(word in topic_lower for word in ['academic', 'research', 'study', 'thesis']):
            return self.design_library.get_template('academic-professional')
        else:
            return self.design_library.get_default()
    
    def list_available_designs(self) -> Dict[str, str]:
        """List available design templates"""
        templates = self.design_library.list_templates()
        result = {}
        for key, name in templates.items():
            template = self.design_library.get_template(key)
            result[key] = f"{name} - {template.description}"
        return result


# Global selector instance
design_selector = DesignSelector()
