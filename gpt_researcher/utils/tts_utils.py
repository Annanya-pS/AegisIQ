"""Text-to-speech utilities for GPT Researcher."""
from ..config.config import Config


def generate_speech(text: str, cfg: Config) -> None:
    """
    Generate speech from text (disabled by default).
    
    Args:
        text: Text to convert to speech
        cfg: Config object
        
    Raises:
        NotImplementedError: If TTS is disabled (default)
    """
    if not cfg.enable_tts:
        raise NotImplementedError(
            "Text-to-Speech is disabled with AiPipe.\n"
            "To enable local TTS:\n"
            "1. Set ENABLE_TTS=true in .env\n"
            "2. Install local TTS: pip install TTS (Coqui) or piper-tts\n"
            "3. Implement TTS logic in gpt_researcher/utils/tts_utils.py"
        )
    
    # Placeholder for local TTS implementation
    print("TTS is enabled but not implemented. Add Coqui TTS or Piper here.")
    # Example: from TTS.api import TTS; tts = TTS(...); tts.tts_to_file(text, ...)