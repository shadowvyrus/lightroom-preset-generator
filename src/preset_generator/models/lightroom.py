from typing import Dict
from pydantic import BaseModel, Field, confloat, conint

class HSLChannel(BaseModel):
    """HSL adjustments for a single color channel."""
    hue: confloat(ge=-100.0, le=100.0) = Field(..., description="Hue shift (-100 to +100)")
    saturation: confloat(ge=-100.0, le=100.0) = Field(..., description="Saturation (-100 to +100)")
    luminance: confloat(ge=-100.0, le=100.0) = Field(..., description="Luminance (-100 to +100)")

class LightroomSettings(BaseModel):
    """Complete Lightroom edit settings from Light, Color, and Effects panels."""
    
    # === LIGHT PANEL ===
    exposure: float = Field(0.0, description="Overall brightness (-5.0 to +5.0)")
    contrast: float = Field(0.0, description="Contrast (-100 to +100)")
    highlights: float = Field(0.0, description="Bright tones (-100 to +100)")
    shadows: float = Field(0.0, description="Dark tones (-100 to +100)")
    whites: float = Field(0.0, description="Brightest whites (-100 to +100)")
    blacks: float = Field(0.0, description="Darkest blacks (-100 to +100)")
    texture: float = Field(0.0, description="Fine detail (-100 to +100)")
    clarity: float = Field(0.0, description="Midtone contrast (-100 to +100)")
    dehaze: float = Field(0.0, description="Atmospheric haze (-100 to +100)")
    
    # === COLOR PANEL ===
    temperature: float = Field(0.0, description="White balance temp (-100 to +100)")
    tint: float = Field(0.0, description="White balance tint (-100 to +100)")
    vibrance: float = Field(0.0, description="Selective saturation (-100 to +100)")
    saturation: float = Field(0.0gem, description="Global saturation (-100 to +100)")
    
    # HSL (8 color channels)
    hsl: Dict[str, HSLChannel] = Field(
        default_factory=lambda: {
            "red": HSLChannel(hue=0, saturation=0, luminance=0),
            "orange": HSLChannel(hue=0, saturation=0, luminance=0),
            "yellow": HSLChannel(hue=0, saturation=0, luminance=0),
            "green": HSLChannel(hue=0, saturation=0, luminance=0),
            "aqua": HSLChannel(hue=0, saturation=0, luminance=0),
            "blue": HSLChannel(hue=0, saturation=0, luminance=0),
            "purple": HSLChannel(hue=0, saturation=0, luminance=0),
            "magenta": HSLChannel(hue=0, saturation=0, luminance=0),
        },
        description="HSL adjustments per color channel"
    )
    
    # === EFFECTS PANEL ===
    vignetting: float = Field(..., description="Lens vignetting (-100 to +100)")
    
    # Optional advanced (add later if needed)
    grain_amount: conint(ge=0, le=100) = Field(0, description="Grain amount")
    grain_size: conint(ge=0, le=100) = Field(25, description="Grain size")
    grain_roughness: conint(ge=0, le=100) = Field(50, description="Grain roughness")
