
import streamlit as st
import os
import tempfile
import base64
from datetime import datetime

from router import identify_media
from agent import analyze_media

# =====================================================
# LOAD LOGO IMAGE
# =====================================================

logo_path = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "logo.png"
)

logo_base64 = None

if os.path.exists(logo_path):
    with open(logo_path, "rb") as logo_file:
        logo_base64 = base64.b64encode(
            logo_file.read()
        ).decode("utf-8")


# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="TruthLens AI | Cyber Intelligence",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

if "page" not in st.session_state:
    st.session_state.page = "home"


# =====================================================
# LOAD BACKGROUND IMAGE
# =====================================================

BACKGROUND_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "background.png"
)

if not os.path.exists(BACKGROUND_PATH):
    st.error(
        "Background image not found. "
        "Please place background.png beside app.py."
    )
    st.stop()

with open(BACKGROUND_PATH, "rb") as image_file:
    background_image = base64.b64encode(
        image_file.read()
    ).decode("utf-8")


# =====================================================
# CYBERSECURITY CSS
# =====================================================

st.html("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap');

* {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background-image:
        linear-gradient(
            rgba(2, 8, 25, 0.38),
            rgba(2, 8, 25, 0.48)
        ),
        url("data:image/png;base64,BACKGROUND_IMAGE");

    background-size: cover;
    background-position: center center;
    background-repeat: no-repeat;
    background-attachment: fixed;
    color: white;
}

.stApp::before {
    content: "";
    position: fixed;
    inset: 0;
    pointer-events: none;
    z-index: 0;
    opacity: .2;
    background-image:
        linear-gradient(rgba(48,222,177,.10) 1px,transparent 1px),
        linear-gradient(90deg,rgba(48,222,177,.10) 1px,transparent 1px);
    background-size: 48px 48px;
}

.stApp::after {
    content: "";
    position: fixed;
    width: 450px;
    height: 450px;
    top: 10%;
    left: 35%;
    border-radius: 50%;
    pointer-events: none;
    background: rgba(0,255,170,.07);
    filter: blur(110px);
    animation: pulse 7s ease-in-out infinite alternate;
}

@keyframes pulse {
    from { transform: scale(.8); opacity: .4; }
    to { transform: scale(1.3); opacity: 1; }
}

@keyframes float {
    0%,100% { transform: translateY(0); }
    50% { transform: translateY(-12px); }
}

@keyframes glow {
    0%,100% { box-shadow: 0 0 15px rgba(0,255,170,.12); }
    50% { box-shadow: 0 0 35px rgba(0,255,170,.35); }
}

.block-container {
    max-width: 1350px;
    padding: 2rem 5% 3rem;
    position: relative;
    z-index: 1;
}

header[data-testid="stHeader"] {
    background: transparent;
}

footer {
    visibility: hidden;
}

.brand {
    color: white;
    font-size: 27px;
    font-weight: 900;
    letter-spacing: -1px;
}

.brand span {
    color: #35e8b0;
}

.nav-text {
    color: #8ca8b9;
    font-size: 11px;
    letter-spacing: 2px;
    font-weight: 700;
}

.hero {
    text-align: center;
    padding: 65px 20px 35px;
}

/* LOGO IMAGE */

.logo-container {
    display: flex;
    justify-content: center;
    align-items: center;
    margin: 0 auto 25px;
}

.truthlens-logo {
    width: 120px;
    height: 120px;
    object-fit: contain;
    animation: float 4s ease-in-out infinite;
    filter: drop-shadow(0 0 15px rgba(55,239,184,.5));
}

/* ORIGINAL SHIELD STYLE */

.shield {
    width: 105px;
    height: 105px;
    margin: 0 auto 25px;
    border: 1px solid rgba(55,239,184,.55);
    border-radius: 28px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 55px;
    background: linear-gradient(145deg,rgba(22,91,87,.35),rgba(4,25,43,.8));
    animation: float 4s ease-in-out infinite, glow 4s infinite;
}

.hero-label {
    color: #46e9b6;
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 4px;
}

.hero-title {
    color: white;
    font-size: clamp(42px,7vw,76px);
    font-weight: 900;
    letter-spacing: -4px;
    line-height: 1.2;
    margin-top: 15px;
    text-shadow: 0 0 35px rgba(41,228,179,.2);
}

.hero-title span {
    color: #42e9b4;
}

.hero-subtitle {
    color: #b7d2dc;
    font-size: 22px;
    margin-top: 18px;
    letter-spacing: 1px;
}

.hero-description {
    max-width: 700px;
    margin: 20px auto;
    color: #8da8b8;
    line-height: 1.9;
    font-size: 14px;
}

.status-pill {
    display: inline-block;
    border: 1px solid rgba(52,230,177,.4);
    background: rgba(20,180,130,.10);
    padding: 10px 18px;
    border-radius: 30px;
    color: #55edba;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 2px;
    margin-top: 12px;
}

.section-heading {
    color: white;
    font-size: 24px;
    font-weight: 800;
    margin: 25px 0 7px;
}

.section-subtitle {
    color: #829eae;
    font-size: 13px;
    margin-bottom: 20px;
}

.feature-card {
    background: linear-gradient(145deg,rgba(16,43,58,.92),rgba(7,23,37,.95));
    border: 1px solid rgba(67,206,179,.25);
    border-radius: 17px;
    padding: 25px 15px;
    text-align: center;
    min-height: 155px;
}

.feature-icon {
    font-size: 32px;
    margin-bottom: 13px;
}

.feature-title {
    color: white;
    font-weight: 800;
    font-size: 14px;
}

.feature-description {
    color: #829eae;
    font-size: 11px;
    margin-top: 9px;
    line-height: 1.7;
}

.panel {
    background: rgba(10,30,45,.88);
    border: 1px solid rgba(68,201,174,.25);
    border-radius: 17px;
    padding: 24px;
    margin-bottom: 20px;
}

.panel-title {
    color: white;
    font-size: 18px;
    font-weight: 800;
    margin-bottom: 10px;
}

.panel-description {
    color: #91aab8;
    font-size: 13px;
    line-height: 1.8;
}

.metric-card {
    background: rgba(12,37,52,.92);
    border: 1px solid rgba(56,208,172,.22);
    padding: 20px;
    border-radius: 14px;
    min-height: 105px;
}

.metric-label {
    color: #829eae;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 1.5px;
}

.metric-value {
    color: #4ce9b7;
    font-size: 23px;
    font-weight: 900;
    margin-top: 13px;
}

.footer {
    text-align: center;
    color: #688594;
    font-size: 11px;
    letter-spacing: 1px;
    padding: 35px 0 10px;
}


/* ANIMATED BUTTONS */

.stButton > button {
    position: relative;
    overflow: hidden;
    background: linear-gradient(
        110deg,
        #087f60,
        #16b88a,
        #087f60
    );
    background-size: 200% 200%;
    color: white;
    border: 1px solid #38e8b2;
    border-radius: 10px;
    padding: 13px 20px;
    font-weight: 800;
    letter-spacing: 1px;
    width: 100%;
    transition: all 0.35s ease-in-out;
    animation: buttonGlow 2.5s ease-in-out infinite alternate;
}

.stButton > button:hover {
    background-position: 100% 50%;
    background: linear-gradient(
        110deg,
        #10a77a,
        #24d6a3,
        #087f60
    );
    color: white;
    border: 1px solid #8affd8;
    transform: translateY(-5px) scale(1.03);
    box-shadow:
        0 0 15px rgba(32,230,170,.65),
        0 0 30px rgba(32,230,170,.35);
}

.stButton > button:active {
    transform: scale(0.95);
    box-shadow: 0 0 30px rgba(32,230,170,.8);
}

@keyframes buttonGlow {
    from {
        box-shadow: 0 0 6px rgba(32,230,170,.2);
    }
    to {
        box-shadow:
            0 0 18px rgba(32,230,170,.55),
            0 0 28px rgba(32,230,170,.2);
    }
}

.stDownloadButton > button {
    background: #102c3a;
    color: #54e9b9;
    border: 1px solid #287e70;
    border-radius: 10px;
    width: 100%;
}

[data-testid="stFileUploader"] {
    background: rgba(9,29,44,.9);
    border: 1px dashed #38b997;
    border-radius: 12px;
    padding: 15px;
}

[data-testid="stFileUploader"] label,
[data-testid="stFileUploader"] small {
    color: #d4e8eb !important;
}

[data-testid="stMetricValue"] {
    color: #4ce9b7;
}

[data-testid="stMetricLabel"] {
    color: #8ca8b9;
}

hr {
    border-color: rgba(80,180,160,.2);
}

</style>
""".replace(
    "BACKGROUND_IMAGE", background_image
).replace(
    "LOGO_IMAGE", logo_base64 if logo_base64 else ""
))


# =====================================================
# HEADER
# =====================================================

def show_header():

    left, right = st.columns([2, 1])

    with left:
        st.html("""
        <div class="brand">🛡️ TruthLens<span> AI</span></div>
        <div class="nav-text">CYBERSECURITY & DIGITAL FORENSICS</div>
        """)

    with right:
        st.html("""
        <div style="text-align:right;color:#45e9b5;
        font-size:11px;font-weight:800;padding-top:12px;">
        ● SYSTEM ONLINE
        </div>
        """)

    st.divider()


# =====================================================
# HOME PAGE
# =====================================================

def show_home():

    show_header()

    # LOGO DISPLAY

    if logo_base64:
        logo_html = f"""
        <div class="logo-container">
            <img src="data:image/png;base64,{logo_base64}"
                 class="truthlens-logo">
        </div>
        """
    else:
        logo_html = """
        <div class="shield">🛡️</div>
        """

    st.html(f"""
    <div class="hero">

        {logo_html}

        <div class="hero-label">
            ✧ THE DIGITAL INTELLIGENCE CENTER ✧
        </div>

        <div class="hero-title">
            TruthLens <span>AI</span>
        </div>

        <div class="hero-subtitle">
            See Beyond the Surface.
        </div>

        <div class="hero-description">
            An intelligent digital media verification platform
            designed to identify manipulated digital content
            and support authenticity verification through
            AI-powered analysis.
        </div>

        <div class="status-pill">
            ● CYBER INTELLIGENCE SYSTEM ACTIVE
        </div>

    </div>
    """)

    st.html("""
    <div style="text-align:center;margin:20px 0 25px;">
        <div class="section-heading">DIGITAL MEDIA INTELLIGENCE</div>
        <div class="section-subtitle">
            One platform. Three media formats. Smarter verification.
        </div>
    </div>
    """)

    col1, col2, col3 = st.columns(3)

    features = [
        ("🖼️", "IMAGE ANALYSIS",
         "Inspect digital images through the verification workflow."),
        ("🎬", "VIDEO ANALYSIS",
         "Support video media inspection and analysis."),
        ("🎙️", "AUDIO ANALYSIS",
         "Support audio media verification.")
    ]

    for col, feature in zip([col1, col2, col3], features):
        with col:
            st.html(f"""
            <div class="feature-card">
                <div class="feature-icon">{feature[0]}</div>
                <div class="feature-title">{feature[1]}</div>
                <div class="feature-description">{feature[2]}</div>
            </div>
            """)

    st.write("")

    start_col = st.columns([1, 1, 1])[1]

    with start_col:
        if st.button("🚀 GET STARTED", use_container_width=True):
            st.session_state.page = "dashboard"
            st.rerun()

    st.html("""
    <div class="footer">
        TRUTHLENS AI · DIGITAL MEDIA AUTHENTICITY PLATFORM<br><br>
        SECURE · INTELLIGENT · TRUSTWORTHY
    </div>
    """)


# =====================================================
# DASHBOARD PAGE
# =====================================================

def show_dashboard():

    show_header()

    top_left, top_right = st.columns([3, 1])

    with top_left:
        st.html("""
        <div class="section-heading">
            CYBER INTELLIGENCE DASHBOARD
        </div>
        <div class="section-subtitle">
            Upload and inspect digital media for verification.
        </div>
        """)

    with top_right:
        if st.button("← HOME"):
            st.session_state.page = "home"
            st.rerun()

    st.html('<div class="section-heading">SYSTEM OVERVIEW</div>')

    metrics = [
        ("SUPPORTED MEDIA", "03"),
        ("MEDIA ROUTER", "ONLINE"),
        ("INTEGRITY CHECK", "ACTIVE"),
        ("AI DETECTION", "PENDING")
    ]

    cols = st.columns(4)

    for col, (label, value) in zip(cols, metrics):
        with col:
            st.html(f"""
            <div class="metric-card">
                <div class="metric-label">{label}</div>
                <div class="metric-value">{value}</div>
            </div>
            """)

    st.html("""
    <div class="section-heading">MEDIA VERIFICATION</div>
    <div class="section-subtitle">
        Upload your digital media file to begin verification.
    </div>
    """)

    upload_col, workflow_col = st.columns([1.4, 1])

    with upload_col:

        st.html("""
        <div class="panel">
            <div class="panel-title">📂 Upload Media</div>
            <div class="panel-description">
                Supported formats: JPG, JPEG, PNG, WEBP,
                MP4, AVI, MOV, MKV, MP3, WAV, AAC and M4A.
            </div>
        </div>
        """)

        uploaded_file = st.file_uploader(
            "Select your image, video or audio file",
            type=[
                "jpg", "jpeg", "png", "webp",
                "mp4", "avi", "mov", "mkv",
                "mp3", "wav", "aac", "m4a"
            ],
            key="media_upload"
        )

    with workflow_col:

        st.html("""
        <div class="panel">
            <div class="panel-title">⚡ Verification Workflow</div>
            <div class="panel-description">
                01. Media Upload<br><br>
                02. File Type Identification<br><br>
                03. SHA-256 Integrity Check<br><br>
                04. AI Detection Integration<br><br>
                05. Evidence Report Generation
            </div>
        </div>
        """)

    if uploaded_file is not None:

        file_bytes = uploaded_file.getvalue()
        extension = os.path.splitext(uploaded_file.name)[1]

        temp_path = None

        try:
            with tempfile.NamedTemporaryFile(
                delete=False,
                suffix=extension
            ) as temp_file:

                temp_file.write(file_bytes)
                temp_path = temp_file.name

            media_type = identify_media(temp_path)

            st.html('<div class="section-heading">ASSET INFORMATION</div>')

            a, b, c = st.columns(3)

            a.metric("FILE NAME", uploaded_file.name)
            b.metric("MEDIA TYPE", media_type.upper())
            c.metric("FILE SIZE", f"{len(file_bytes)/1024:.2f} KB")

            if media_type == "image":
                st.image(
                    file_bytes,
                    caption="Uploaded Image",
                    width=450
                )

            elif media_type == "video":
                st.video(file_bytes)

            elif media_type == "audio":
                st.audio(file_bytes)

            if media_type == "unsupported":
                st.error("Unsupported media format.")

            else:

                st.html('<div class="section-heading">VERIFICATION ENGINE</div>')

                if st.button(
                    "🔍 START MEDIA VERIFICATION",
                    use_container_width=True
                ):

                    with st.spinner("Calculating file integrity..."):

                        result = analyze_media(
    temp_path,
    file_bytes
)

                    st.session_state.verification_result = result
                    st.session_state.verified_filename = uploaded_file.name

                    st.success("Integrity analysis completed!")

        except Exception as error:
            st.error(f"Unable to process this file: {error}")

        finally:
            if temp_path and os.path.exists(temp_path):
                os.unlink(temp_path)

    # =================================================
    # RESULTS
    # =================================================

    if "verification_result" in st.session_state:

        result = st.session_state.verification_result

        st.html('<div class="section-heading">ANALYSIS RESULTS</div>')

        st.markdown("### Verification Summary")

        st.write(
            "**File:**",
            st.session_state.get("verified_filename", "Unknown")
        )

        st.write(
            "**Integrity Status:**",
            result.get("status", "Not available")
        )

        st.write(
            "**AI Detection Status:**",
            result.get("ai_status", "Not available")
        )

        st.write(
            "**Verdict:**",
            result.get("verdict", "Not determined")
        )

        score = result.get("authenticity_score")

        st.write(
            "**Authenticity Score:**",
            f"{score}%" if score is not None else "Not available"
        )

        st.write("**SHA-256 File Fingerprint:**")

        st.code(result.get("file_hash", "Not available"))

        st.write("**Analysis Findings:**")

        for finding in result.get("explanation", []):
            st.write("✓", finding)

        # EVIDENCE REPORT

        report = f"""
TRUTHLENS AI
DIGITAL MEDIA VERIFICATION REPORT
=================================

File: {st.session_state.get("verified_filename")}
Date: {datetime.now().strftime("%d-%m-%Y %H:%M:%S")}

Media Type: {result.get("media_type")}
Integrity Status: {result.get("status")}
AI Detection Status: {result.get("ai_status")}
Verdict: {result.get("verdict")}
Authenticity Score: {result.get("authenticity_score")}

SHA-256:
{result.get("file_hash")}

FINDINGS:
""" + "\n".join(
            "- " + str(item)
            for item in result.get("explanation", [])
        )

        st.download_button(
            "📄 DOWNLOAD EVIDENCE REPORT",
            data=report,
            file_name="TruthLens_Evidence_Report.txt",
            mime="text/plain",
            use_container_width=True
        )

    st.html("""
    <div class="footer">
        TRUTHLENS AI · CYBERSECURITY & DIGITAL FORENSICS
    </div>
    """)


# =====================================================
# APPLICATION NAVIGATION
# =====================================================

if st.session_state.page == "home":
    show_home()

elif st.session_state.page == "dashboard":
    show_dashboard()
