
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
    model: str = "sdxl-turbo"

class ReplicateImageGenerator:
    """
    Generate professional illustrations using Replicate (SDXL Turbo).
    Extremely fast and cost-effective (~$0.002 per image).
    """
    
    def __init__(self, api_key: Optional[str] = None, cache_dir: str = "generated_images"):
        self.api_key = api_key or os.getenv("REPLICATE_API_TOKEN")
        self.cache_dir = Path(cache_dir)
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        # SDXL Turbo model on Replicate
        self.model_version = "stability-ai/sdxl-turbo"
        self.api_url = "https://api.replicate.com/v1/predictions"
        self.cache_index_file = self.cache_dir / "replicate_cache_index.json"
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

    def generate_image(self, prompt: str, name: str = "fig") -> Optional[GeneratedImage]:
        """Generate image via Replicate."""
        if not self.api_key:
            print("⚠️ Replicate API token missing.")
            return None

        prompt_hash = self._get_prompt_hash(prompt)
        if prompt_hash in self.cache_index:
            path = self.cache_index[prompt_hash]
            if os.path.exists(path):
                return GeneratedImage(url=f"file://{path}", local_path=path, prompt=prompt)

        print(f"   ⚡ Generating Replicate image: {name[:30]}...")
        
        try:
            headers = {
                "Authorization": f"Token {self.api_key}",
                "Content-Type": "application/json"
            }
            
            # SDXL Turbo on Replicate
            data = {
                "version": "a00f0c67ccc62b668c8c0d0d030ad335c0568bc56b35f8ebb2067edfd3d72224",
                "input": {
                    "prompt": prompt,
                    "num_inference_steps": 1
                }
            }

            response = requests.post(self.api_url, headers=headers, json=data)
            if response.status_code == 201:
                prediction = response.json()
                get_url = prediction["urls"]["get"]
                
                # Poll for completion
                max_retries = 30
                retries = 0
                while retries < max_retries:
                    poll_resp = requests.get(get_url, headers=headers)
                    prediction = poll_resp.json()
                    status = prediction["status"]
                    
                    if status == "succeeded":
                        # Output for SDXL Turbo can be a list or a single string
                        output = prediction.get("output")
                        image_url = output[0] if isinstance(output, list) else output
                        
                        local_path = self._download_image(image_url, name)
                        if local_path:
                            self.cache_index[prompt_hash] = local_path
                            self._save_cache_index()
                            return GeneratedImage(url=f"file://{local_path}", local_path=local_path, prompt=prompt)
                        break
                    elif status == "failed":
                        print(f"   ❌ Replicate prediction failed: {prediction.get('error')}")
                        return None
                    
                    time.sleep(1)
                    retries += 1
            else:
                print(f"   ❌ Replicate API error: {response.status_code} - {response.text}")
                return None
        except Exception as e:
            print(f"   ❌ Replicate generation failed: {e}")
            return None

    def _download_image(self, url: str, name: str) -> Optional[str]:
        try:
            response = requests.get(url, timeout=30)
            filename = f"replicate_{int(time.time())}.png"
            filepath = self.cache_dir / filename
            with open(filepath, 'wb') as f:
                f.write(response.content)
            return str(filepath.absolute())
        except Exception as e:
            print(f"   ⚠️ Failed to download Replicate image: {e}")
            return None
