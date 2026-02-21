import json
import logging
import os
from typing import Sequence

from google import genai
from google.genai import types
from google.api_core import exceptions as google_exceptions  # type: ignore

from preset_generator.models.lightroom import LightroomSettings

logger = logging.getLogger(__name__)
GEMINI_MODEL = "gemini-2.5-flash"

def _get_client() -> genai.Client:
    """Create authenticated Gemini client from GEMINI_API_KEY env var.

    Raises:
        RuntimeError: Missing GEMINI_API_KEY or client instantiation failure.
    """
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        logger.error("GEMINI_API_KEY not set in environment.")
        raise RuntimeError("GEMINI_API_KEY not set in environment.")

    try:
        logger.debug("Creating Gemini client.")
        return genai.Client(api_key=api_key)
    except Exception as exc:
        logger.exception("Failed to create Gemini client.")
        raise RuntimeError(f"Failed to create Gemini client: {exc}") from exc

def generate_lightroom_settings_from_images(
    image_bytes: Sequence[bytes],
    prompt: str,
) -> LightroomSettings:
    """Generate Lightroom settings by comparing two images.

    Args:
        image_bytes: List of exactly 2 image bytes [edited_photo, raw_photo].
            Supported: PNG, JPEG (auto-detected).
        prompt: Text instruction for Gemini (e.g., "Extract Lightroom settings").

    Returns:
        LightroomSettings: Validated model with exposure, HSL, effects, etc.

    Raises:
        ValueError: Wrong number of images.
        RuntimeError: API failure, network error, or invalid model response.
    """
    if len(image_bytes) != 2:
        logger.error("Expected 2 images, got %d.", len(image_bytes))
        raise ValueError("Expected exactly 2 images: [edited, raw].")

    logger.info("Generating Lightroom settings using %s.", GEMINI_MODEL)
    
    client = _get_client()
    
    parts = [
        prompt,
        types.Part.from_bytes(data=image_bytes[0], mime_type="image/png"),
        types.Part.from_bytes(data=image_bytes[1], mime_type="image/png"),
    ]

    try:
        logger.debug("Calling Gemini API.")
        response = client.models.generate_content(model=GEMINI_MODEL, contents=parts)
    except Exception as exc:
        logger.exception("Gemini API call failed.")
        raise RuntimeError(f"Gemini API call failed: {exc}") from exc

    # Extract JSON
    try:
        logger.debug("Parsing Gemini response.")
        text_chunks = [part.text for part in response.parts if getattr(part, "text", None)]
        json_str = "".join(text_chunks).strip()
        
        if not json_str:
            logger.error("Empty response from Gemini.")
            raise RuntimeError("Gemini returned empty response.")
            
    except Exception as exc:
        logger.exception("Failed to parse Gemini response.")
        raise RuntimeError(f"Failed to parse Gemini response: {exc}") from exc

    # Validate against Pydantic model
    try:
        logger.debug("Validating JSON against LightroomSettings.")
        json.loads(json_str)  # quick sanity check
        settings = LightroomSettings.model_validate_json(json_str)
        logger.info("Successfully generated Lightroom settings.")
        return settings
        
    except Exception as exc:
        logger.error("Invalid LightroomSettings JSON from Gemini: %s\nPayload: %s", exc, json_str)
        raise RuntimeError(f"Gemini returned invalid settings JSON: {exc}") from exc