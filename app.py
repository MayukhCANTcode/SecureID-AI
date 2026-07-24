import streamlit as st
from PIL import Image

# Page Config
st.set_page_config(
    page_title="VeriLens AI",
    page_icon="shield",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS — Dark Banking Theme
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

    .stApp {
        font-family: 'Inter', sans-serif;
    }

    .main-title {
        font-family: 'Inter', sans-serif;
        font-size: 2.8rem !important;
        font-weight: 800;
        background: linear-gradient(135deg, #60a5fa, #a78bfa);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0;
    }

    .sub-title {
        font-family: 'Inter', sans-serif;
        font-size: 1.2rem !important;
        font-weight: 400;
        color: #94a3b8;
        margin-top: 0.25rem;
        margin-bottom: 1.5rem;
    }

    .stButton > button {
        background: linear-gradient(135deg, #3b82f6, #6366f1);
        color: white;
        font-weight: 600;
        border-radius: 10px;
        padding: 0.75rem 2rem;
        border: none;
        width: 100%;
        transition: all 0.3s ease-in-out;
        box-shadow: 0 4px 15px rgba(59, 130, 246, 0.3);
    }

    .stButton > button:hover {
        background: linear-gradient(135deg, #2563eb, #4f46e5);
        box-shadow: 0 6px 20px rgba(59, 130, 246, 0.5);
        transform: translateY(-1px);
    }

    .status-card {
        padding: 1.25rem;
        border: 1px solid #334155;
        border-radius: 12px;
        background-color: #1e293b;
        text-align: center;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.3);
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }

    .status-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 15px rgba(0, 0, 0, 0.4);
    }

    .badge-pass {
        background-color: rgba(16, 185, 129, 0.15);
        color: #34d399;
        padding: 0.3rem 0.85rem;
        border-radius: 9999px;
        font-weight: 600;
        font-size: 0.85rem;
        display: inline-block;
        border: 1px solid rgba(16, 185, 129, 0.3);
    }

    .badge-warning {
        background-color: rgba(245, 158, 11, 0.15);
        color: #fbbf24;
        padding: 0.3rem 0.85rem;
        border-radius: 9999px;
        font-weight: 600;
        font-size: 0.85rem;
        display: inline-block;
        border: 1px solid rgba(245, 158, 11, 0.3);
    }

    .badge-fail {
        background-color: rgba(239, 68, 68, 0.15);
        color: #f87171;
        padding: 0.3rem 0.85rem;
        border-radius: 9999px;
        font-weight: 600;
        font-size: 0.85rem;
        display: inline-block;
        border: 1px solid rgba(239, 68, 68, 0.3);
    }

    /* Tab styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background-color: #1e293b;
        border-radius: 12px;
        padding: 0.5rem;
    }

    .stTabs [data-baseweb="tab"] {
        border-radius: 8px;
        padding: 0.5rem 1.25rem;
        color: #94a3b8;
        font-weight: 500;
    }

    .stTabs [aria-selected="true"] {
        background-color: #334155 !important;
        color: #e2e8f0 !important;
    }

    /* Metric styling */
    [data-testid="stMetric"] {
        background-color: #1e293b;
        border: 1px solid #334155;
        border-radius: 10px;
        padding: 1rem;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.2);
    }

    [data-testid="stMetricLabel"] {
        color: #94a3b8 !important;
    }

    [data-testid="stMetricValue"] {
        color: #e2e8f0 !important;
    }

    /* Expander styling */
    .streamlit-expanderHeader {
        background-color: #1e293b;
        border-radius: 8px;
        color: #e2e8f0;
    }

    /* Table styling */
    .stTable {
        border-radius: 8px;
        overflow: hidden;
    }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background-color: #0f172a;
        border-right: 1px solid #1e293b;
    }

    /* File uploader */
    [data-testid="stFileUploader"] {
        border: 2px dashed #334155;
        border-radius: 12px;
        padding: 1rem;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.markdown("### Navigation")
    selection = st.radio(
        "Go to",
        ["Upload Document", "Analysis Dashboard", "AI Verification"],
        label_visibility="hidden"
    )
    st.markdown("---")
    st.markdown("### Security Status")
    st.success("End-to-End Encryption: ON")
    st.info("System Status: Operational")

# Helper function for fraud badges
def get_badge(status):
    if status == "PASS":
        return '<span class="badge-pass">PASS</span>'
    elif status == "WARNING":
        return '<span class="badge-warning">WARNING</span>'
    else:
        return '<span class="badge-fail">FAIL</span>'

# Main Content
if selection == "Upload Document":
    st.markdown('<h1 class="main-title">SecureID AI</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-title">AI-Powered Document Fraud Detection & Verification</p>', unsafe_allow_html=True)

    st.markdown("#### Upload Document")
    st.caption("Upload a clear, legible copy of an identity document (JPG, JPEG, PNG).")

    uploaded_file = st.file_uploader(
        "Upload Document",
        type=["jpg", "jpeg", "png"],
        help="Supported formats: JPG, JPEG, PNG.",
        label_visibility="collapsed"
    )

    if uploaded_file is not None:
        image = Image.open(uploaded_file)

        col_l, col_c, col_r = st.columns([1, 2, 1])
        with col_c:
            st.image(image, caption=uploaded_file.name, use_column_width=True)

        verify = st.button("Start Verification", type="primary")

        if verify:
            with st.spinner("Running full verification pipeline..."):
                from src.image_quality import analyze_image_quality
                quality_results = analyze_image_quality(image)

                from src.ocr import extract_text_from_image
                ocr_results = extract_text_from_image(image)

                from src.validator import identify_document_type
                doc_info = identify_document_type(ocr_results['full_text'])

                if doc_info['type'] == "Aadhaar Card":
                    from src.field_extractor import extract_fields
                    fields = extract_fields(ocr_results['full_text'], doc_info['type'])
                else:
                    fields = {"Status": "Field extraction not yet supported for this document type."}

                from src.fraud_detection import run_fraud_checks, calculate_fraud_score
                fraud_results = run_fraud_checks(image)
                scoring = calculate_fraud_score(fraud_results)

                from src.llm import generate_verification_report
                report_markdown = generate_verification_report(
                    doc_info['type'], fields, ocr_results['full_text'], fraud_results
                )

                # Save all results to session state
                st.session_state['verified'] = True
                st.session_state['quality_results'] = quality_results
                st.session_state['ocr_results'] = ocr_results
                st.session_state['doc_info'] = doc_info
                st.session_state['fields'] = fields
                st.session_state['fraud_results'] = fraud_results
                st.session_state['scoring'] = scoring
                st.session_state['report_markdown'] = report_markdown

            st.success("Verification complete!")
            st.markdown("---")

            # ========== TABS ==========
            tab1, tab2, tab3, tab4 = st.tabs([
                "Uploaded Image",
                "OCR & Fields",
                "Fraud Detection",
                "Verification Report"
            ])

            # ----- Tab 1: Uploaded Image -----
            with tab1:
                st.subheader("Document Overview")

                c1, c2 = st.columns(2)
                c1.metric("Detected Document", doc_info['type'])
                c2.metric("Classification Confidence", doc_info['confidence'])

                st.markdown("---")
                st.subheader("Image Quality Metrics")

                q1, q2, q3, q4 = st.columns(4)
                q1.metric("Resolution", quality_results["Resolution"])
                q2.metric("Blur", quality_results["Blur"])
                q3.metric("Brightness", quality_results["Brightness"])
                q4.metric("Contrast", quality_results["Contrast"])

                st.metric("Overall Image Quality", quality_results["Overall Quality"])
                quality_val = int(quality_results["Overall Quality"].replace("%", ""))
                st.progress(quality_val / 100.0)

            # ----- Tab 2: OCR & Fields -----
            with tab2:
                st.subheader("Extracted Information")

                st.metric("OCR Confidence", f"{ocr_results['confidence']*100:.1f}%")

                if doc_info['type'] == "Aadhaar Card":
                    st.markdown("#### Structured Fields")
                    table_data = [{"Field": k, "Extracted Value": v} for k, v in fields.items()]
                    st.table(table_data)

                with st.expander("View Raw OCR Text", expanded=False):
                    if ocr_results['full_text']:
                        st.code(ocr_results['full_text'], language=None)
                    else:
                        st.info("No text detected in this image.")

            # ----- Tab 3: Fraud Detection -----
            with tab3:
                st.subheader("Fraud Security Checks")

                f1, f2, f3, f4 = st.columns(4)
                for col, (check_name, status) in zip(
                    [f1, f2, f3, f4],
                    fraud_results.items()
                ):
                    col.markdown(
                        f'<div class="status-card"><b>{check_name}</b><br><br>{get_badge(status)}</div>',
                        unsafe_allow_html=True,
                    )

                st.markdown("<br>", unsafe_allow_html=True)

                # Risk score card
                if scoring['risk_level'] == "Low":
                    risk_color = "#34d399"
                    bg_color = "rgba(16, 185, 129, 0.1)"
                    border_color = "rgba(16, 185, 129, 0.4)"
                elif scoring['risk_level'] == "Medium":
                    risk_color = "#fbbf24"
                    bg_color = "rgba(245, 158, 11, 0.1)"
                    border_color = "rgba(245, 158, 11, 0.4)"
                else:
                    risk_color = "#f87171"
                    bg_color = "rgba(239, 68, 68, 0.1)"
                    border_color = "rgba(239, 68, 68, 0.4)"

                st.markdown(f"""
                <div style="background-color:{bg_color}; border:2px solid {border_color}; border-radius:12px;
                            padding:2rem; text-align:center; margin-top:1rem;
                            box-shadow:0 4px 15px rgba(0,0,0,0.3);">
                    <h2 style="color:{risk_color}; margin-bottom:0; font-family:'Inter',sans-serif;">
                        Overall Risk: {scoring['risk_level']}</h2>
                    <h1 style="color:{risk_color}; font-size:4rem; margin:0; font-weight:800;">
                        {scoring['score']}<span style="font-size:1.5rem; font-weight:600;">/100</span></h1>
                    <p style="color:{risk_color}; margin-top:0; font-weight:600;
                              text-transform:uppercase; letter-spacing:1px;">
                        Fraud Risk Score</p>
                </div>
                """, unsafe_allow_html=True)

            # ----- Tab 4: Verification Report -----
            with tab4:
                st.subheader("AI Verification Report")
                with st.container(border=True):
                    st.markdown(report_markdown)

elif selection == "Analysis Dashboard":
    st.markdown('<h1 class="main-title">Analysis Dashboard</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-title">Aggregate statistics from the latest verification</p>', unsafe_allow_html=True)

    if st.session_state.get('verified'):
        quality_results = st.session_state['quality_results']
        fraud_results = st.session_state['fraud_results']
        scoring = st.session_state['scoring']
        doc_info = st.session_state['doc_info']

        # Row 1: Key Metrics
        st.subheader("Key Metrics")
        k1, k2, k3, k4 = st.columns(4)
        k1.metric("Document Type", doc_info['type'])
        k2.metric("Image Quality", quality_results['Overall Quality'])
        k3.metric("Fraud Score", f"{scoring['score']}/100")
        k4.metric("Risk Level", scoring['risk_level'])

        st.markdown("---")

        # Row 2: Image Quality Breakdown
        st.subheader("Image Quality Breakdown")
        q1, q2, q3, q4 = st.columns(4)
        q1.metric("Resolution", quality_results['Resolution'])
        q2.metric("Blur", quality_results['Blur'])
        q3.metric("Brightness", quality_results['Brightness'])
        q4.metric("Contrast", quality_results['Contrast'])

        quality_val = int(quality_results['Overall Quality'].replace('%', ''))
        st.progress(quality_val / 100.0)

        st.markdown("---")

        # Row 3: Fraud Checks Summary
        st.subheader("Fraud Checks Summary")
        pass_count = sum(1 for v in fraud_results.values() if v == 'PASS')
        warn_count = sum(1 for v in fraud_results.values() if v == 'WARNING')
        fail_count = sum(1 for v in fraud_results.values() if v == 'FAIL')
        total = len(fraud_results)

        s1, s2, s3, s4 = st.columns(4)
        s1.metric("Total Checks", total)
        s2.metric("Passed", pass_count)
        s3.metric("Warnings", warn_count)
        s4.metric("Failed", fail_count)

        # Show individual check results
        for check_name, status in fraud_results.items():
            col_a, col_b = st.columns([3, 1])
            col_a.markdown(f"**{check_name}**")
            col_b.markdown(get_badge(status), unsafe_allow_html=True)

        st.markdown("---")

        # Risk card
        if scoring['risk_level'] == "Low":
            risk_color, bg_color, border_color = "#34d399", "rgba(16,185,129,0.1)", "rgba(16,185,129,0.4)"
        elif scoring['risk_level'] == "Medium":
            risk_color, bg_color, border_color = "#fbbf24", "rgba(245,158,11,0.1)", "rgba(245,158,11,0.4)"
        else:
            risk_color, bg_color, border_color = "#f87171", "rgba(239,68,68,0.1)", "rgba(239,68,68,0.4)"

        st.markdown(f"""
        <div style="background-color:{bg_color}; border:2px solid {border_color}; border-radius:12px;
                    padding:2rem; text-align:center; margin-top:1rem; box-shadow:0 4px 15px rgba(0,0,0,0.3);">
            <h2 style="color:{risk_color}; margin-bottom:0;">Overall Risk: {scoring['risk_level']}</h2>
            <h1 style="color:{risk_color}; font-size:4rem; margin:0; font-weight:800;">
                {scoring['score']}<span style="font-size:1.5rem; font-weight:600;">/100</span></h1>
            <p style="color:{risk_color}; margin-top:0; font-weight:600; text-transform:uppercase; letter-spacing:1px;">
                Fraud Risk Score</p>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.warning("No verification data available yet. Please upload and verify a document first.")

elif selection == "AI Verification":
    st.markdown('<h1 class="main-title">AI Verification</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-title">Detailed AI-powered fraud detection and OCR analysis</p>', unsafe_allow_html=True)

    if st.session_state.get('verified'):
        ocr_results = st.session_state['ocr_results']
        doc_info = st.session_state['doc_info']
        fields = st.session_state['fields']
        report_markdown = st.session_state['report_markdown']

        # Document identification
        st.subheader("Document Identification")
        d1, d2 = st.columns(2)
        d1.metric("Detected Document", doc_info['type'])
        d2.metric("Classification Confidence", doc_info['confidence'])

        st.markdown("---")

        # Extracted fields
        st.subheader("Extracted Fields")
        if doc_info['type'] == "Aadhaar Card":
            table_data = [{"Field": k, "Extracted Value": v} for k, v in fields.items()]
            st.table(table_data)
        else:
            st.info(f"Structured field extraction is not yet supported for {doc_info['type']}.")

        st.markdown("---")

        # OCR output
        st.subheader("OCR Output")
        st.metric("OCR Confidence", f"{ocr_results['confidence']*100:.1f}%")
        with st.expander("View Raw OCR Text", expanded=True):
            if ocr_results['full_text']:
                st.code(ocr_results['full_text'], language=None)
            else:
                st.info("No text detected.")

        st.markdown("---")

        # AI Report
        st.subheader("AI Verification Report")
        with st.container(border=True):
            st.markdown(report_markdown)
    else:
        st.warning("No verification data available yet. Please upload and verify a document first.")
