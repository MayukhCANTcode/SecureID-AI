import os
import google.generativeai as genai
from PIL import Image
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if api_key and api_key != "your_api_key_here":
    genai.configure(api_key=api_key)

def extract_text_from_image(image: Image.Image) -> dict:
    """
    Extracts text from a PIL image using Gemini Vision API instead of PaddleOCR.
    Returns the full text and a mocked confidence score.
    """
    if not api_key or api_key == "your_api_key_here":
        return {
            "full_text": "Error: GEMINI_API_KEY not found. Please set it in .env to use AI OCR.",
            "confidence": 0.0
        }
        
    try:
        model = genai.GenerativeModel("gemini-2.5-flash")
        
        prompt = "Extract all legible text from this image exactly as it appears. Output only the extracted text. Do not add any extra commentary or markdown formatting."
        
        response = model.generate_content([prompt, image])
        extracted_text = response.text.strip()
        
        return {
            "full_text": extracted_text,
            "confidence": 0.98 # Mock high confidence since Gemini is highly accurate
        }
    except Exception as e:
        return {
            "full_text": f"OCR Failed: {str(e)}",
            "confidence": 0.0
        }
