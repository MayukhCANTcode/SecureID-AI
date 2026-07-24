import cv2
import numpy as np
from PIL import Image

def analyze_image_quality(image: Image.Image) -> dict:
    """
    Analyzes the quality of an image (Resolution, Blur, Brightness, Contrast).
    Returns a dictionary with the results.
    """
    # Convert PIL Image to OpenCV format (numpy array)
    img_array = np.array(image.convert('RGB'))
    # Convert RGB to BGR for OpenCV
    img_bgr = img_array[:, :, ::-1].copy()
    # Convert to grayscale for metrics
    gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
    
    # 1. Resolution
    height, width = gray.shape
    resolution_str = f"{width} × {height}"
    
    # 2. Blur (Laplacian Variance)
    laplacian_var = cv2.Laplacian(gray, cv2.CV_64F).var()
    if laplacian_var < 100:
        blur_status = "Poor"
        blur_score = max(0, laplacian_var / 100)
    elif laplacian_var < 300:
        blur_status = "Acceptable"
        blur_score = min(1.0, laplacian_var / 300)
    else:
        blur_status = "Good"
        blur_score = 1.0
        
    # 3. Brightness (Mean intensity)
    brightness = np.mean(gray)
    if brightness < 50:
        brightness_status = "Poor"
        bright_score = max(0, brightness / 50)
    elif brightness > 210:
        brightness_status = "Poor"
        bright_score = max(0, (255 - brightness) / 45)
    elif brightness < 90 or brightness > 170:
        brightness_status = "Acceptable"
        # Score based on distance from ideal 127
        dist = abs(brightness - 127)
        bright_score = max(0.5, 1.0 - (dist / 127))
    else:
        brightness_status = "Normal"
        bright_score = 1.0
        
    # 4. Contrast (RMS contrast / standard deviation)
    contrast = gray.std()
    if contrast < 20:
        contrast_status = "Poor"
        contrast_score = max(0, contrast / 20)
    elif contrast < 40:
        contrast_status = "Acceptable"
        contrast_score = min(1.0, contrast / 40)
    else:
        contrast_status = "Good"
        contrast_score = 1.0
        
    # Overall Quality (Weighted average)
    overall_score = (blur_score * 0.4) + (contrast_score * 0.3) + (bright_score * 0.3)
    overall_quality = f"{int(overall_score * 100)}%"
    
    return {
        "Resolution": resolution_str,
        "Blur": blur_status,
        "Brightness": brightness_status,
        "Contrast": contrast_status,
        "Overall Quality": overall_quality
    }
