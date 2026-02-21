# lightroom-preset-generator
Project using GenAI to get Lightroom settings and create presets from a reference image.
A local web tool that uses Gemini Flash to analyze photo edits and extract Lightroom-style adjustment settings from before/after image pairs.

## Features

- Compare raw vs. edited photos to extract precise Lightroom settings (exposure, contrast, HSL, etc.)
- Structured JSON output validated with Pydantic models
- Extensible prompt specs for different edit styles (moody, natural, cinematic)
- Streamlit web interface for drag-and-drop image analysis
- Production-ready Poetry + src layout

## Quick Start

1. **Clone and install dependencies:**
```bash
git clone lightroom-preset-generator
cd photo-edit-analyzer
poetry install
```
2. **Setup Gemini API Key**
cp .env.example .env
# Edit .env and add your GEMINI_API_KEY

3. **Run Streamlit app**
```bash
poetry run streamlit run src/photo_edit_analyzer/app.py
```

