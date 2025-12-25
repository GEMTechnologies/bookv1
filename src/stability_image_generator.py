
import os
import requests
import json
import time
import hashlib
from typing import Optional
from pathlib import Path
from dotenv import load_dotenv
from dataclasses import dataclass

load_dotenv()

@dataclass
class GeneratedImage:
    """Represents a generated image."""
    url: str
    local_path: Optional[str] = None
    prompt: str = ""
    model: str = "sdxl"

class StabilityImageGenerator:
    """
    Generate professional illustrations using Stability AI (Ultra-cheap alternative).
    Uses SDXL or Stable Image Core for high-quality academic graphics.
    """
    
    def __init__(self, api_key: Optional[str] = None, cache_dir: str = "generated_images"):
        self.api_key = api_key or os.getenv("STABILITY_API_KEY")
        self.cache_dir = Path(cache_dir)
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        # Stability uses credits. $10 = 1000 credits. 
        # Stable Image Core is 3 credits (~$0.03)
        self.api_url = "https://api.stability.ai/v2beta/stable-image/generate/core"
        self.cache_index_file = self.cache_dir / "stability_cache_index.json"
        self.cache_index = self._load_cache_index()

    def _load_cache_index(self) -> dict:
        if self.cache_index_file.exists():
            with open(self.cache_index_file, 'r') as f:
                return json.load(f)
        return {}

    def _save_cache_index(self):
        with open(self.cache_index_file, 'w') as f:
            json.dump(self.cache_index, f, indent=2)

    def _get_prompt_hash(self, prompt: str) -> str:
        return hashlib.md5(prompt.encode()).hexdigest()[:16]

    def generate_image(self, prompt: str, name: str = "fig", aspect_ratio: str = "1:1") -> Optional[GeneratedImage]:
        """Generate image via Stability AI."""
        if not self.api_key:
            print("⚠️ Stability API key missing.")
            return None

        prompt_hash = self._get_prompt_hash(prompt)
        if prompt_hash in self.cache_index:
            path = self.cache_index[prompt_hash]
            if os.path.exists(path):
                return GeneratedImage(url=f"file://{path}", local_path=path, prompt=prompt)

        print(f"   ✨ Generating Stability AI image: {name[:30]}...")
        
        try:
            # Stability v2 API uses multipart/form-data
            response = requests.post(
                self.api_url,
                headers={
                    "authorization": f"Bearer {self.api_key}",
                    "accept": "image/*"
                },
                files={"none": ""},
                data={
                    "prompt": prompt,
                    "output_format": "png"
                },
            )

            if response.status_code == 200:
                filename = f"stability_{int(time.time())}.png"
                local_path = self.cache_dir / filename
                with open(local_path, 'wb') as f:
                    f.write(response.content)
                
                self.cache_index[prompt_hash] = str(local_path.absolute())
                self._save_cache_index()
                
                return GeneratedImage(url=f"file://{local_path}", local_path=str(local_path.absolute()), prompt=prompt)
            else:
                print(f"   ❌ Stability API error: {response.status_code} - {response.text}")
                return None
        except Exception as e:
            print(f"   ❌ Stability generation failed: {e}")
            return None
