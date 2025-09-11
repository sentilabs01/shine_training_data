import google.generativeai as genai
import os
import json
from PIL import Image
import io
import time
import requests
import base64

# Configure Gemini API: prefer GOOGLE_API_KEY (fallback to OPENAI_API_KEY for convenience)
api_key = os.environ.get("GOOGLE_API_KEY") or os.environ.get("OPENAI_API_KEY")
if not api_key:
    raise RuntimeError(
        "Missing API key. Set environment variable GOOGLE_API_KEY with your Google API key."
    )
genai.configure(api_key=api_key)

# Define image generation prompts and annotation details
IMAGE_DATA = {
    "acne": {
        "mild": {
            "prompt": "Close-up of a face with a few small, scattered pimples and blackheads, clear skin otherwise, natural lighting.",
            "annotations": {"detected": True, "percentage": 0.05, "spot_count": 5, "confidence": 0.8}
        },
        "moderate": {
            "prompt": "Close-up of a face with several inflamed red pimples, some whiteheads, and blackheads, slightly oily skin, natural lighting.",
            "annotations": {"detected": True, "percentage": 0.15, "spot_count": 15, "confidence": 0.9}
        },
        "severe": {
            "prompt": "Front-facing portrait with many inflamed red pimples and a few small cysts, realistic human proportions, moderate redness and some light scarring, natural soft lighting, natural skin texture, not exaggerated or grotesque.",
            "annotations": {"detected": True, "percentage": 0.22, "spot_count": 22, "confidence": 0.93}
        }
    },
    "fine_lines_wrinkles": {
        "mild": {
            "prompt": "Close-up of an eye area with subtle fine lines around the outer corners, smooth skin texture, soft lighting.",
            "annotations": {"detected": True, "percentage": 0.03, "spot_count": 3, "confidence": 0.75}
        },
        "moderate": {
            "prompt": "Close-up of a forehead with visible wrinkles, some deeper lines, and slightly uneven skin tone, natural lighting.",
            "annotations": {"detected": True, "percentage": 0.10, "spot_count": 10, "confidence": 0.85}
        },
        "severe": {
            "prompt": "Close-up of a face with deep wrinkles on the forehead, around the eyes, and mouth, sagging skin, uneven pigmentation, harsh lighting.",
            "annotations": {"detected": True, "percentage": 0.25, "spot_count": 25, "confidence": 0.92}
        }
    },
    "aging": {
        "early_signs": {
            "prompt": "Close-up of a face with some loss of elasticity, a few fine lines, and slight dullness, natural lighting.",
            "annotations": {"detected": True, "percentage": 0.07, "spot_count": 7, "confidence": 0.8}
        },
        "moderate": {
            "prompt": "Close-up of a face with noticeable wrinkles, some sagging, age spots, and uneven skin tone, natural lighting.",
            "annotations": {"detected": True, "percentage": 0.18, "spot_count": 18, "confidence": 0.88}
        },
        "advanced": {
            "prompt": "Close-up of an elderly face with pronounced wrinkles, significant sagging, prominent age spots, and thin, fragile skin, harsh lighting.",
            "annotations": {"detected": True, "percentage": 0.35, "spot_count": 35, "confidence": 0.95}
        }
    },
    "hyperpigmentation": {
        "mild": {
            "prompt": "Close-up of a face with a few light brown spots (freckles or sun spots), otherwise clear skin, natural lighting.",
            "annotations": {"detected": True, "percentage": 0.04, "spot_count": 4, "confidence": 0.78}
        },
        "moderate": {
            "prompt": "Close-up of a face with several darker brown patches (melasma or post-inflammatory hyperpigmentation), uneven skin tone, natural lighting.",
            "annotations": {"detected": True, "percentage": 0.12, "spot_count": 12, "confidence": 0.87}
        },
        "severe": {
            "prompt": "Front-facing portrait with pronounced, well-defined hyperpigmented patches (melasma and post-inflammatory hyperpigmentation) on cheeks and forehead; distinct, irregular edges with realistic variation in tone (medium to dark brown), visible pores and natural skin texture showing through; avoid muddy smears; soft even lighting for clinical clarity.",
            "annotations": {"detected": True, "percentage": 0.22, "spot_count": 18, "confidence": 0.92}
        }
    },
    "textured_skin": {
        "slight": {
            "prompt": "Close-up of a face with slightly uneven skin texture, some minor bumps or roughness, natural lighting.",
            "annotations": {"detected": True, "percentage": 0.06, "spot_count": 6, "confidence": 0.77}
        },
        "moderate": {
            "prompt": "Close-up of a face with noticeable rough patches, small bumps, and enlarged pores, natural lighting.",
            "annotations": {"detected": True, "percentage": 0.16, "spot_count": 16, "confidence": 0.86}
        },
        "severe": {
            "prompt": "Close-up of a face with significant unevenness, prominent bumps, scars, and large pores, harsh lighting.",
            "annotations": {"detected": True, "percentage": 0.32, "spot_count": 32, "confidence": 0.94}
        }
    },
    "redness": {
        "mild": {
            "prompt": "Front-facing portrait with subtle facial erythema focused on cheeks and around nose, light diffused redness with visible natural skin texture, soft even lighting.",
            "annotations": {"detected": True, "percentage": 0.08, "spot_count": 0, "confidence": 0.80}
        },
        "moderate": {
            "prompt": "Front-facing portrait with noticeable facial redness across cheeks and nose, a few visible superficial capillaries, realistic color variation, soft even lighting.",
            "annotations": {"detected": True, "percentage": 0.16, "spot_count": 0, "confidence": 0.88}
        },
        "severe": {
            "prompt": "Front-facing portrait with widespread facial erythema on cheeks, nose, and chin, distinct but realistic telangiectasia in areas, natural skin detail preserved, soft even lighting, not oversaturated.",
            "annotations": {"detected": True, "percentage": 0.30, "spot_count": 0, "confidence": 0.93}
        }
    },
    "pore_size": {
        "mild": {
            "prompt": "Front-facing portrait with slightly visible pores around the nose and central cheeks; realistic skin texture with gentle shine, soft lighting.",
            "annotations": {"detected": True, "percentage": 0.05, "spot_count": 0, "confidence": 0.78}
        },
        "moderate": {
            "prompt": "Front-facing portrait with clearly visible enlarged pores on nose and cheeks; realistic texture, mild oiliness, even lighting for clinical clarity.",
            "annotations": {"detected": True, "percentage": 0.12, "spot_count": 0, "confidence": 0.86}
        },
        "severe": {
            "prompt": "Front-facing portrait with large, open pores prominently visible on the T-zone and cheeks; detailed yet natural texture, no blur, soft even lighting.",
            "annotations": {"detected": True, "percentage": 0.22, "spot_count": 0, "confidence": 0.92}
        }
    }
}

# Output directory (override with environment variable OUTPUT_DIR); defaults to ./output_images
OUTPUT_DIR = os.environ.get("OUTPUT_DIR") or os.path.join(os.getcwd(), "output_images")

# Model can be overridden with GEMINI_IMAGE_MODEL
MODEL_ID = os.environ.get(
    "GEMINI_IMAGE_MODEL", "models/gemini-2.0-flash-preview-image-generation"
)

# Delay between requests to avoid rate limits (seconds)
DELAY_SECONDS = int(os.environ.get("GENERATION_DELAY_SECONDS", "30"))

# Prefix added to every prompt to encourage full-face selfie composition
SELFIE_PREFIX = os.environ.get(
    "SELFIE_PREFIX",
    (
        "Generate a realistic photographic selfie of a single person, "
        "front-facing, entire head and shoulders visible, centered, eye-level camera, "
        "neutral background, evenly lit, eyes open, no occlusions, no hands or objects "
        "blocking the face. Apply the following specific skin details:"
    ),
)

def generate_and_annotate_images():
    # Use REST API for image generation to explicitly request image output
    normalized_model = MODEL_ID
    if normalized_model.startswith("models/"):
        normalized_model = normalized_model.split("/", 1)[1]
    endpoint = (
        f"https://generativelanguage.googleapis.com/v1beta/models/{normalized_model}:generateContent"
    )
    headers = {"Content-Type": "application/json", "x-goog-api-key": api_key}

    # Request both text and image modalities as required by the image-generation model
    # Using REST: specify responseModalities to include IMAGE
    generation_config = {"responseModalities": ["TEXT", "IMAGE"]}

    for condition, severities in IMAGE_DATA.items():
        for severity, data in severities.items():
            prompt = f"{SELFIE_PREFIX} {data['prompt']}"
            annotations = data["annotations"]

            output_subdir = os.path.join(OUTPUT_DIR, condition, severity)
            os.makedirs(output_subdir, exist_ok=True)

            print(f"Generating image for {condition} - {severity}...")
            try:
                payload = {
                    "contents": [
                        {
                            "role": "user",
                            "parts": [{"text": prompt}],
                        }
                    ],
                    "generationConfig": generation_config,
                }

                resp = requests.post(endpoint, headers=headers, json=payload, timeout=120)
                if resp.status_code != 200:
                    try:
                        err = resp.json()
                    except Exception:
                        err = {"message": resp.text}
                    print(
                        f"Error generating image for {condition} - {severity}: {resp.status_code} {err}"
                    )
                else:
                    data_json = resp.json()
                    candidates = data_json.get("candidates", [])
                    if not candidates:
                        print(f"No candidates found for {condition} - {severity}.")
                    for i, candidate in enumerate(candidates):
                        content = candidate.get("content", {})
                        parts = content.get("parts", [])
                        if not parts:
                            print(f"No content parts found for {condition} - {severity}.")
                            continue
                        for part in parts:
                            inline = part.get("inlineData") or part.get("inline_data")
                            if inline and inline.get("data"):
                                image_bytes = io.BytesIO(base64.b64decode(inline["data"]))
                                image = Image.open(image_bytes)

                                image_filename = f"{condition}_{severity}_{i}.png"
                                image_path = os.path.join(output_subdir, image_filename)
                                image.save(image_path)
                                print(f"Saved image: {image_path}")

                                # Create annotation file
                                annotation_filename = f"{condition}_{severity}_{i}.json"
                                annotation_path = os.path.join(output_subdir, annotation_filename)

                                annotation_data = {
                                    "image_filename": image_filename,
                                    "skin_condition": condition,
                                    "severity": severity,
                                    "annotations": annotations,
                                    "prompt_used": prompt,
                                }
                                with open(annotation_path, "w") as f:
                                    json.dump(annotation_data, f, indent=4)
                                print(f"Saved annotation: {annotation_path}")
                            else:
                                print(
                                    f"No inline image data returned for {condition} - {severity}."
                                )
            except Exception as e:
                print(f"Error generating image for {condition} - {severity}: {e}")

            # Respect delay between API calls to mitigate rate limits
            if DELAY_SECONDS > 0:
                print(f"Waiting {DELAY_SECONDS}s before next generation...")
                time.sleep(DELAY_SECONDS)

if __name__ == "__main__":
    generate_and_annotate_images()


