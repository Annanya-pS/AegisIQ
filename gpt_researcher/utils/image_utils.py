"""Image generation utilities for GPT Researcher."""
import os
import urllib.parse
from typing import Optional
from ..config.config import Config


def generate_image(prompt: str, cfg: Config) -> Optional[str]:
    """
    Generate image using configured provider.
    
    Args:
        prompt: Image generation prompt
        cfg: Config object
        
    Returns:
        str: Image URL or None if disabled
    """
    provider = cfg.image_provider.lower()
    
    if provider == "disabled":
        print("Image generation is disabled. Set IMAGE_PROVIDER=pollinations or sdwebui")
        return None
    
    elif provider == "pollinations":
        return generate_image_pollinations(prompt)
    
    elif provider == "sdwebui":
        return generate_image_sdwebui(prompt, cfg.sdwebui_base_url)
    
    else:
        raise ValueError(f"Unknown IMAGE_PROVIDER: {provider}. Use pollinations, sdwebui, or disabled")


def generate_image_pollinations(prompt: str) -> str:
    """
    Generate image via Pollinations.ai (free, no auth required).
    
    Args:
        prompt: Image generation prompt
        
    Returns:
        str: Direct URL to generated image
    """
    encoded = urllib.parse.quote(prompt)
    return f"https://image.pollinations.ai/prompt/{encoded}"


def generate_image_sdwebui(prompt: str, base_url: str) -> Optional[str]:
    """
    Generate image via AUTOMATIC1111 sd-webui-openai-api.
    
    Args:
        prompt: Image generation prompt
        base_url: Base URL of sd-webui instance
        
    Returns:
        str: Image URL or None on failure
    """
    try:
        from openai import OpenAI
        
        client = OpenAI(
            api_key="not-needed",
            base_url=f"{base_url}/v1"
        )
        
        response = client.images.generate(
            model="sd-v1-5",
            prompt=prompt,
            n=1,
            size="512x512"
        )
        
        return response.data[0].url
    
    except Exception as e:
        print(f"SD WebUI image generation failed: {e}")
        print(f"Ensure AUTOMATIC1111 is running at {base_url} with sd-webui-openai-api extension")
        return None