import cv2
import numpy as np
from PIL import Image

def run_fraud_checks(image: Image.Image) -> dict:
    """
    Runs rule-based fraud detection checks.
    Returns PASS, WARNING, or FAIL for each check.
    """
    img_array = np.array(image.convert('RGB'))
    img_bgr = img_array[:, :, ::-1]
    gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
    height, width = gray.shape
    
    results = {}
    
    # 1. Blur Detection
    laplacian_var = cv2.Laplacian(gray, cv2.CV_64F).var()
    if laplacian_var < 50:
        results["Blur Detection"] = "FAIL"
    elif laplacian_var < 150:
        results["Blur Detection"] = "WARNING"
    else:
        results["Blur Detection"] = "PASS"
        
    # 2. Cropped Image Detection
    aspect_ratio = width / height
    if aspect_ratio < 0.5 or aspect_ratio > 2.5:
        results["Cropped Image Detection"] = "FAIL"
    elif aspect_ratio < 0.7 or aspect_ratio > 2.0:
        results["Cropped Image Detection"] = "WARNING"
    else:
        results["Cropped Image Detection"] = "PASS"
        
    # 3. Brightness Detection
    brightness = np.mean(gray)
    if brightness < 30 or brightness > 225:
        results["Brightness Detection"] = "FAIL"
    elif brightness < 60 or brightness > 200:
        results["Brightness Detection"] = "WARNING"
    else:
        results["Brightness Detection"] = "PASS"
        
    # 4. Low Resolution Detection
    total_pixels = width * height
    if total_pixels < 300000: # ~640x480
        results["Low Resolution Detection"] = "FAIL"
    elif total_pixels < 800000: # ~1024x768
        results["Low Resolution Detection"] = "WARNING"
    else:
        results["Low Resolution Detection"] = "PASS"
        
    return results

def calculate_fraud_score(fraud_results: dict) -> dict:
    """
    Calculates a fraud score (0-100) and risk level (Low, Medium, High).
    Higher score means higher risk of fraud/unusable document.
    """
    score = 0
    for result in fraud_results.values():
        if result == "FAIL":
            score += 25
        elif result == "WARNING":
            score += 10
            
    # Cap score at 100
    score = min(100, score)
    
    if score <= 20:
        risk_level = "Low"
    elif score <= 50:
        risk_level = "Medium"
    else:
        risk_level = "High"
        
    return {
        "score": score,
        "risk_level": risk_level
    }
