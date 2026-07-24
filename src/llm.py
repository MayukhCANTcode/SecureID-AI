import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

# Configure Gemini
api_key = os.getenv("GEMINI_API_KEY")
if api_key and api_key != "your_api_key_here":
    genai.configure(api_key=api_key)

def generate_verification_report(doc_type: str, fields: dict, ocr_text: str, fraud_results: dict) -> str:
    """
    Generates a professional verification report using Gemini based on all inputs.
    """
    if not api_key or api_key == "your_api_key_here":
        return "⚠️ **Error:** `GEMINI_API_KEY` not found or invalid in environment. Please add it to your `.env` file."
        
    prompt = f"""
    You are an expert KYC Document Verification AI. 
    Review the following extracted details from an identity document and generate a professional verification report.
    
    Detected Document: {doc_type}
    
    Extracted Fields:
    {fields}
    
    Raw OCR Text:
    {ocr_text}
    
    Fraud Detection Results:
    {fraud_results}
    
    Format your response EXACTLY with the following sections:
    
    ### Summary
    (1-2 sentences summarizing the findings)
    
    ### Detailed Analysis
    - (Bullet points detailing if mandatory fields were found)
    - (Bullet points on image quality / fraud alerts)
    
    ### Recommendation
    (1 sentence final recommendation: e.g., Safe for automated verification, Manual review required, or Rejected)
    
    Keep it concise, professional, and directly address the provided data. Do not make up information.
    """
    
    try:
        model = genai.GenerativeModel("gemini-2.5-flash")
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Failed to generate report using AI: {str(e)}"
