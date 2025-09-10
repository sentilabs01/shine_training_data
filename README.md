# Shine Training Data

AI-generated skin condition images for training computer vision models, with structured annotations for machine learning applications.

## Overview

This project generates synthetic skin condition images using Google's Gemini 2.0 Flash image generation model. Each image is paired with detailed JSON annotations containing metadata about the skin condition, severity, and detection confidence scores.

## Features

- **6 Skin Condition Categories**: Acne, Fine Lines & Wrinkles, Aging, Hyperpigmentation, Textured Skin, Redness, and Pore Size
- **3 Severity Levels**: Mild, Moderate, and Severe for each condition
- **Structured Annotations**: JSON files with detection metadata, confidence scores, and prompt information
- **Rate Limiting**: Configurable delays to respect API quotas
- **Full-Face Selfies**: Optimized prompts for face detection compatibility

## Generated Dataset Structure

```
output_images/
├── acne/
│   ├── mild/
│   │   ├── acne_mild_0.png
│   │   └── acne_mild_0.json
│   ├── moderate/
│   └── severe/
├── fine_lines_wrinkles/
├── aging/
├── hyperpigmentation/
├── textured_skin/
├── redness/
└── pore_size/
```

## Setup

### Prerequisites

- Python 3.8+
- Google API key with Gemini access

### Installation

1. Clone the repository:
```bash
git clone https://github.com/sentilabs01/shine_training_data.git
cd shine_training_data
```

2. Create virtual environment:
```bash
python -m venv .venv
.venv\Scripts\activate  # Windows
# or
source .venv/bin/activate  # Linux/Mac
```

3. Install dependencies:
```bash
pip install -U google-generativeai pillow requests
```

4. Set environment variables:
```bash
# Required
set GOOGLE_API_KEY=your_api_key_here

# Optional
set OUTPUT_DIR=C:\path\to\output_images
set GENERATION_DELAY_SECONDS=30
set SELFIE_PREFIX="Front-facing selfie, full head and shoulders..."
```

## Usage

### Generate All Images

```bash
python generate_skin_images.py
```

### Customize Generation

- **Delay between requests**: Set `GENERATION_DELAY_SECONDS` (default: 30)
- **Output directory**: Set `OUTPUT_DIR` (default: `./output_images`)
- **Selfie prompt**: Set `SELFIE_PREFIX` to customize face framing
- **Model**: Set `GEMINI_IMAGE_MODEL` to use different models

### Example Environment Setup (PowerShell)

```powershell
$env:GOOGLE_API_KEY = "your_api_key_here"
$env:OUTPUT_DIR = "$PWD\output_images"
$env:GENERATION_DELAY_SECONDS = "30"
python .\generate_skin_images.py
```

## Annotation Format

Each image is paired with a JSON annotation file:

```json
{
    "image_filename": "acne_mild_0.png",
    "skin_condition": "acne",
    "severity": "mild",
    "annotations": {
        "detected": true,
        "percentage": 0.05,
        "spot_count": 5,
        "confidence": 0.8
    },
    "prompt_used": "Full prompt used for generation"
}
```

## Cost Estimation

- **Images per run**: ~24 (6 conditions × 4 severities)
- **Cost per image**: ~$0.03 (Google Gemini pricing)
- **Total cost per run**: ~$0.72

## Rate Limits

The script includes built-in rate limiting to respect Google's API quotas:
- Free tier: ~10 requests/minute
- Default delay: 30 seconds between requests
- Adjustable via `GENERATION_DELAY_SECONDS`

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

This project is open source. Please check the license file for details.

## Support

For issues and questions, please open an issue on GitHub or contact the maintainers.
