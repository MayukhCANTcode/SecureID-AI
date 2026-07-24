# SecureID AI

AI-powered document fraud detection and verification system built with Streamlit and Google Gemini.

SecureID AI automates identity document verification by combining computer vision, optical character recognition, rule-based fraud detection, and large language model analysis into a single streamlined pipeline.

---

## System Architecture

![System Architecture](assets/system_architecture.png)

### Pipeline Flow

```mermaid
flowchart LR
    subgraph User
        A[Document Upload]
    end

    subgraph Frontend
        B[Streamlit UI -- app.py]
    end

    subgraph Processing Modules
        C[Image Quality\nimage_quality.py\nOpenCV]
        D[OCR Extraction\nocr.py\nGemini Vision]
        E[Document Classifier\nvalidator.py]
        F[Field Extractor\nfield_extractor.py]
        G[Fraud Detection\nfraud_detection.py\nOpenCV]
        H[Report Generator\nllm.py\nGemini LLM]
    end

    subgraph External
        I[Google Gemini API]
    end

    subgraph Output
        J[Uploaded Image Tab]
        K[OCR and Fields Tab]
        L[Fraud Detection Tab]
        M[Verification Report Tab]
    end

    A --> B
    B --> C
    B --> D
    B --> E
    B --> F
    B --> G
    B --> H
    D --> I
    H --> I
    C --> J
    D --> K
    E --> K
    F --> K
    G --> L
    H --> M
```

### Data Flow

1. The user uploads an identity document image through the Streamlit interface.
2. The image is passed through six processing modules in sequence:
   - **Image Quality** analyzes resolution, blur, brightness, and contrast using OpenCV.
   - **OCR** sends the image to Google Gemini Vision to extract all visible text.
   - **Document Classifier** matches keywords from the OCR output to determine the document type.
   - **Field Extractor** applies regex patterns to parse structured fields from the recognized text.
   - **Fraud Detection** runs rule-based checks on the image using OpenCV.
   - **Report Generator** sends all collected data to Google Gemini to produce a professional verification report.
3. All results are stored in Streamlit session state and rendered across four tabs and two dashboard pages.

---

## Features

- **Image Quality Analysis** -- Evaluates resolution, blur, brightness, and contrast of uploaded documents using OpenCV.
- **AI-Powered OCR** -- Extracts all visible text from identity documents using Google Gemini Vision.
- **Document Classification** -- Automatically identifies the document type (Aadhaar Card, PAN Card, Passport, Driving License) from OCR output.
- **Field Extraction** -- Parses structured fields (Name, DOB, Gender, ID Number, Address) from Aadhaar cards using regex-based extraction.
- **Fraud Detection** -- Runs rule-based security checks for blur, cropping, brightness anomalies, and low resolution. Each check returns PASS, WARNING, or FAIL.
- **Fraud Scoring** -- Aggregates all check results into a single fraud risk score (0-100) and risk level (Low, Medium, High).
- **AI Verification Report** -- Sends all extracted data to Gemini to generate a professional, human-readable verification report with recommendations.
- **Dark Mode UI** -- Modern banking-grade dashboard with dark theme, gradient accents, styled metric cards, and tabbed navigation.

---

## Project Structure

```
SecureID-AI/
|
|-- app.py                  # Main Streamlit application
|-- requirements.txt        # Python dependencies
|-- .env                    # Environment variables (API keys)
|
|-- .streamlit/
|   |-- config.toml         # Streamlit theme configuration
|
|-- src/
|   |-- image_quality.py    # Image quality analysis (OpenCV)
|   |-- ocr.py              # OCR extraction (Gemini Vision)
|   |-- validator.py        # Document type classification
|   |-- field_extractor.py  # Structured field extraction
|   |-- fraud_detection.py  # Rule-based fraud checks and scoring
|   |-- llm.py              # AI report generation (Gemini)
|   |-- utils.py            # Utility functions
|
|-- uploads/                # Uploaded document storage
|-- assets/                 # Static assets
```

---

## Requirements

- Python 3.10+
- A Google Gemini API key

---

## Installation

1. Clone the repository:

```bash
git clone https://github.com/your-username/SecureID-AI.git
cd SecureID-AI
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Create a `.env` file in the project root and add your Gemini API key:

```
GEMINI_API_KEY=your_api_key_here
```

You can obtain a free API key from [Google AI Studio](https://aistudio.google.com/apikey).

4. Run the application:

```bash
streamlit run app.py
```

5. Open your browser at `http://localhost:8501`.

---

## Usage

### Upload Document

Navigate to the "Upload Document" page using the sidebar. Upload a JPG, JPEG, or PNG image of an identity document. Click "Start Verification" to run the full pipeline.

Results are displayed across four tabs:

| Tab                  | Contents                                                   |
|----------------------|------------------------------------------------------------|
| Uploaded Image       | Document type, classification confidence, image quality    |
| OCR and Fields       | Extracted text, confidence score, structured field table    |
| Fraud Detection      | Individual check results with badges, risk score card      |
| Verification Report  | AI-generated professional verification summary             |

### Analysis Dashboard

Displays aggregate statistics from the most recent verification, including key metrics, image quality breakdown, fraud check summary, and the overall risk score.

### AI Verification

Shows a detailed view of the AI analysis: document identification, extracted fields, raw OCR output, and the full Gemini verification report.

---

## Supported Documents

| Document        | Classification | Field Extraction |
|-----------------|----------------|------------------|
| Aadhaar Card    | Yes            | Yes              |
| PAN Card        | Yes            | No               |
| Passport        | Yes            | No               |
| Driving License | Yes            | No               |

Field extraction for PAN, Passport, and Driving License can be added by extending `src/field_extractor.py`.

---

## Fraud Detection Checks

| Check                   | Method                          | Thresholds              |
|-------------------------|---------------------------------|-------------------------|
| Blur Detection          | Laplacian variance (OpenCV)     | FAIL < 50, WARN < 100  |
| Cropped Image Detection | Aspect ratio analysis           | FAIL if ratio > 3       |
| Brightness Detection    | Mean pixel intensity            | FAIL < 40 or > 220     |
| Low Resolution          | Pixel dimensions                | FAIL if < 300px either  |

---

## Tech Stack

| Component          | Technology                        |
|--------------------|-----------------------------------|
| Frontend           | Streamlit                         |
| Image Processing   | OpenCV, Pillow, NumPy             |
| OCR                | Google Gemini Vision              |
| Document AI        | Google Gemini 2.5 Flash           |
| Styling            | Custom CSS (dark banking theme)   |

---

## Environment Variables

| Variable        | Description              | Required |
|-----------------|--------------------------|----------|
| GEMINI_API_KEY  | Google Gemini API key    | Yes      |

---

## License

This project is for educational and demonstration purposes.
