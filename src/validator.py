import re

def identify_document_type(ocr_text: str) -> dict:
    """
    Identifies the document type from OCR text.
    Supported: Aadhaar, PAN, Passport, Driving License, Unknown.
    Returns: dict with 'type' and 'confidence'.
    """
    text = ocr_text.upper()
    
    # Keyword scores
    scores = {
        "Aadhaar Card": 0,
        "PAN Card": 0,
        "Passport": 0,
        "Driving License": 0
    }
    
    # Aadhaar checks
    if "AADHAAR" in text or "AADHAR" in text: scores["Aadhaar Card"] += 50
    if "GOVERNMENT OF INDIA" in text: 
        scores["Aadhaar Card"] += 20
        scores["PAN Card"] += 20
    if "UNIQUE IDENTIFICATION AUTHORITY" in text: scores["Aadhaar Card"] += 50
    if re.search(r'\b\d{4}\s\d{4}\s\d{4}\b', text): scores["Aadhaar Card"] += 40
    
    # PAN checks
    if "INCOME TAX DEPARTMENT" in text: scores["PAN Card"] += 50
    if "PERMANENT ACCOUNT NUMBER" in text: scores["PAN Card"] += 50
    if re.search(r'\b[A-Z]{5}[0-9]{4}[A-Z]{1}\b', text): scores["PAN Card"] += 40
    
    # Passport checks
    if "REPUBLIC OF INDIA" in text: scores["Passport"] += 30
    if "PASSPORT" in text: scores["Passport"] += 50
    if "P<IND" in text: scores["Passport"] += 50
    
    # Driving License checks
    if "DRIVING LICENCE" in text or "DRIVING LICENSE" in text: scores["Driving License"] += 50
    if "TRANSPORT DEPARTMENT" in text: scores["Driving License"] += 30
    if re.search(r'\bDL[-\s]?\d{2}[-\s]?\d{11}\b', text) or re.search(r'\b[A-Z]{2}\d{2}\s?\d{11}\b', text): 
        scores["Driving License"] += 40
        
    # Determine best match
    best_match = max(scores, key=scores.get)
    max_score = scores[best_match]
    
    if max_score >= 50:
        confidence = min(98, 50 + max_score / 2) # max out at 98% as per example
        return {"type": best_match, "confidence": f"{int(confidence)}%"}
    elif max_score > 20:
        return {"type": best_match, "confidence": f"{int(max_score + 30)}%"}
    else:
        return {"type": "Unknown", "confidence": "0%"}
