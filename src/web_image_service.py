
import os
import requests
import urllib.parse
from typing import Optional, List, Dict

class WebImageService:
    """
    Fetches images from public web sources like Wikipedia/Wikimedia Commons.
    Focuses on academic/educational content which is usually Creative Commons licensed.
    """
    def __init__(self, output_dir: str = "output/web_images"):
        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'AcademicBookGenerator/1.0 (Educational Research; contact@example.com)'
        })

    def get_wikipedia_image(self, query: str) -> Optional[str]:
        """
        Search Wikipedia for a page matching the query and get its main image.
        """
        try:
            print(f"      🌍 Searching Wikipedia for: {query}...")
            
            # 1. Search for the most relevant page
            search_url = "https://en.wikipedia.org/w/api.php"
            search_params = {
                "action": "query",
                "format": "json",
                "list": "search",
                "srsearch": query,
                "srlimit": 1
            }
            
            resp = self.session.get(search_url, params=search_params)
            data = resp.json()
            
            if not data.get("query", {}).get("search"):
                print("      ⚠️ No Wikipedia page found.")
                return None
                
            page_title = data["query"]["search"][0]["title"]
            
            # 2. Get high-res image info from that page
            # We look for the 'pageimage' or standard images
            img_params = {
                "action": "query",
                "format": "json",
                "titles": page_title,
                "prop": "pageimages|images",
                "pithumbsize": 1024,  # Request high res thumbnail
                "piprop": "thumbnail|original"
            }
            
            resp = self.session.get(search_url, params=img_params)
            data = resp.json()
            
            pages = data.get("query", {}).get("pages", {})
            if not pages:
                return None
                
            page = list(pages.values())[0]
            
            image_url = None
            
            # Try to get the "page image" (main article image)
            if "thumbnail" in page:
                image_url = page["thumbnail"]["source"]
            elif "original" in page:
                image_url = page["original"]["source"]
            
            if not image_url:
                print("      ⚠️ Page found but no suitable main image.")
                return None
                
            # 3. Download the image
            return self._download_image(image_url, query)
            
        except Exception as e:
            print(f"      ⚠️ Wikipedia search failed: {e}")
            return None

    def _download_image(self, url: str, query: str) -> Optional[str]:
        """Download image from URL to local storage."""
        try:
            # Create safe filename
            safe_query = "".join(c for c in query if c.isalnum() or c in (' ', '-', '_')).strip().replace(' ', '_')
            ext = url.split('.')[-1].split('?')[0]
            if len(ext) > 4: ext = "jpg"
            
            filename = f"wiki_{safe_query}.{ext}"
            filepath = os.path.join(self.output_dir, filename)
            
            # Check if using cache
            if os.path.exists(filepath):
                return filepath
                
            print(f"      ⬇️ Downloading: {url}")
            resp = self.session.get(url, stream=True)
            resp.raise_for_status()
            
            with open(filepath, 'wb') as f:
                for chunk in resp.iter_content(chunk_size=8192):
                    f.write(chunk)
                    
            return filepath
            
        except Exception as e:
            print(f"      ⚠️ Image download failed: {e}")
            return None
