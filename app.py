
# ============================================================
# HANEUL STUDIO PRO INDIA
# Premium Personal Image Analysis & Report Application
# ============================================================

# -------------------------
# 1. PYTHON IMPORTS
# -------------------------

import os
import io
import json
import uuid
import time
import base64
import logging

from pathlib import Path
from datetime import datetime
from typing import Optional, Dict, Any, List

# -------------------------
# 2. APPLICATION FRAMEWORK
# -------------------------

import gradio as gr

# -------------------------
# 3. IMAGE PROCESSING
# -------------------------

import cv2
import numpy as np
from PIL import Image

# -------------------------
# 4. APPLICATION IDENTITY
# -------------------------

APP_NAME = "Haneul Studio Pro"

APP_REGION = "India"

APP_TITLE = "Haneul Studio Pro | India"

APP_DESCRIPTION = (
    "Discover your personal style through intelligent image analysis "
    "and receive a beautifully designed premium report."
)

APP_TAGLINE = "Your Beauty. Your Colours. Your Signature."

# -------------------------
# 5. APPLICATION SETTINGS
# -------------------------

APP_VERSION = "1.0.0"

APP_LANGUAGE = "en"

MAX_PHOTOS = 3

SUPPORTED_IMAGE_FORMATS = [
    ".jpg",
    ".jpeg",
    ".png",
    ".webp",
]

# -------------------------
# 6. FILE AND DIRECTORY SETTINGS
# -------------------------

BASE_DIR = Path(__file__).resolve().parent

LOGO_PATH = BASE_DIR / "logo.png"

UPI_QR_PATH = BASE_DIR / "upi_qr.png"

# -------------------------
# 7. LOGGING
# -------------------------

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)

logger = logging.getLogger("haneul_studio_india")

logger.info("Haneul Studio Pro India application initialized.")


# ============================================================
# SECTION 2 — PREMIUM PASTEL VISUAL DESIGN
# ============================================================

# -------------------------
# 1. PREMIUM COLOUR PALETTE
# -------------------------

PASTEL_COLORS = {
    "page": "#FFF9F7",
    "white": "#FFFFFF",

    "blush": "#F8E4E8",
    "lavender": "#EEE8F7",
    "sage": "#E7EFE7",
    "peach": "#FBE9DE",
    "powder_blue": "#E8F0F8",
    "cream": "#F8F1E6",

    "rose_gold": "#B78C85",
    "soft_gold": "#B89A69",

    "heading": "#443943",
    "body": "#665D66",
    "muted": "#938793",

    "border": "#E9DDE2",
    "success": "#66866F",
    "warning": "#B58B52",
    "error": "#B66B72",
}

# -------------------------
# 2. PREMIUM REPORT PALETTE
# -------------------------

PDF_SECTION_COLORS = [
    PASTEL_COLORS["blush"],
    PASTEL_COLORS["lavender"],
    PASTEL_COLORS["sage"],
    PASTEL_COLORS["peach"],
    PASTEL_COLORS["powder_blue"],
    PASTEL_COLORS["cream"],
]

# -------------------------
# 3. TYPOGRAPHY SETTINGS
# -------------------------

FONT_HEADING = "Georgia, serif"

FONT_BODY = "Arial, sans-serif"

# -------------------------
# 4. APPLICATION THEME
# -------------------------

PREMIUM_CSS = f"""
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@400;500;600;700&display=swap');

:root {{
    --page: {PASTEL_COLORS["page"]};
    --white: {PASTEL_COLORS["white"]};
    --blush: {PASTEL_COLORS["blush"]};
    --lavender: {PASTEL_COLORS["lavender"]};
    --sage: {PASTEL_COLORS["sage"]};
    --peach: {PASTEL_COLORS["peach"]};
    --gold: {PASTEL_COLORS["soft_gold"]};
    --heading: {PASTEL_COLORS["heading"]};
    --body: {PASTEL_COLORS["body"]};
    --border: {PASTEL_COLORS["border"]};
}}

body,
.gradio-container {{
    background: var(--page) !important;
    color: var(--body) !important;
    font-family: 'DM Sans', sans-serif !important;
}}

h1, h2, h3 {{
    font-family: 'Playfair Display', Georgia, serif !important;
    color: var(--heading) !important;
}}

#main-container {{
    max-width: 1050px;
    margin: auto;
}}

.hero-card {{
    background: linear-gradient(
        135deg,
        #F8E4E8 0%,
        #EEE8F7 52%,
        #FBE9DE 100%
    );
    border: 1px solid var(--border);
    border-radius: 24px;
    padding: 36px 28px;
    text-align: center;
    margin-bottom: 24px;
}}

.hero-title {{
    font-family: 'Playfair Display', Georgia, serif;
    font-size: 36px;
    color: var(--heading);
    letter-spacing: 0.3px;
}}

.hero-subtitle {{
    font-size: 14px;
    color: var(--body);
    letter-spacing: 1px;
}}

.section-card {{
    background: var(--white);
    border: 1px solid var(--border);
    border-radius: 18px;
    padding: 24px;
    margin: 16px 0;
    box-shadow: 0 5px 20px rgba(85, 65, 75, 0.045);
}}

.primary-button {{
    background: linear-gradient(
        110deg,
        #B78C85,
        #A98191
    ) !important;
    color: white !important;
    border: none !important;
    border-radius: 12px !important;
    font-weight: 700 !important;
    min-height: 48px;
}}

.secondary-card {{
    background: #F8F1E6;
    border: 1px solid #E9DCCB;
    border-radius: 15px;
    padding: 18px;
}}

.preview-card {{
    background: #F8F4FA;
    border: 1px solid #E8DDEC;
    border-radius: 15px;
    padding: 18px;
}}

.payment-card {{
    background: #FFF7F2;
    border: 1px solid #F0DFD5;
    border-radius: 18px;
    padding: 22px;
    text-align: center;
}}

.status-success {{
    background: #E7EFE7;
    color: #486B50;
    border-radius: 10px;
    padding: 12px;
}}

.status-pending {{
    background: #F8F1E6;
    color: #896D42;
    border-radius: 10px;
    padding: 12px;
}}

footer {{
    display: none !important;
}}
"""

# -------------------------
# 5. PREMIUM PDF PAGE SETTINGS
# -------------------------

PDF_PAGE_MARGIN = 42
PDF_CORNER_RADIUS = 16
PDF_SECTION_SPACING = 20

PDF_TITLE_SIZE = 28
PDF_HEADING_SIZE = 19
PDF_SUBHEADING_SIZE = 13
PDF_BODY_SIZE = 10
PDF_SMALL_SIZE = 8

# -------------------------
# 6. CUSTOMER WORKFLOW LABELS
# -------------------------

WORKFLOW_STEPS = [
    "Upload Photo",
    "Analyse",
    "Preview Report",
    "Submit Payment Proof",
    "Manual Payment Verification",
    "Full Report Unlock",
    "Download PDF",
]

logger.info("Premium pastel design system loaded.")




# ============================================================
# SECTION 3 — WELCOME SCREEN & THREE-PHOTO UPLOAD
# ============================================================

# -------------------------
# 1. WELCOME CONTENT
# -------------------------

WELCOME_TITLE = "Discover Your Signature Style"

WELCOME_DESCRIPTION = (
    "A personalised beauty and colour analysis experience, "
    "created around your unique features."
)

PHOTO_INSTRUCTIONS = """
### Your three photographs

Please upload three clear photographs for your analysis.

1. **Photo 1 — Front view:** Face looking directly at the camera.
2. **Photo 2 — Natural view:** A clear photograph in natural daylight.
3. **Photo 3 — Additional view:** Another clear photograph showing your natural features.

For best results:
- Avoid beauty filters and heavy editing.
- Avoid coloured lighting.
- Keep your face clearly visible.
- Use clear, high-resolution photographs.
"""

# -------------------------
# 2. LOGO DISPLAY
# -------------------------

def get_logo_html():

    if not LOGO_PATH.exists():
        return ""

    try:
        with open(LOGO_PATH, "rb") as logo_file:
            encoded_logo = base64.b64encode(
                logo_file.read()
            ).decode("utf-8")

        return f"""
        <div style="text-align:center; margin-bottom:18px;">
            <img
                src="data:image/png;base64,{encoded_logo}"
                alt="Haneul Studio Pro"
                style="
                    max-width:145px;
                    max-height:145px;
                    object-fit:contain;
                "
            />
        </div>
        """

    except Exception:
        logger.exception("Unable to load studio logo.")
        return ""


# -------------------------
# 3. WELCOME SCREEN
# -------------------------

def create_welcome_screen():

    return f"""
    <div class="hero-card">
        {get_logo_html()}

        <div class="hero-title">
            {WELCOME_TITLE}
        </div>

        <div class="hero-subtitle">
            {APP_TAGLINE}
        </div>

        <div style="
            max-width:680px;
            margin:18px auto 0;
            line-height:1.8;
            font-size:15px;
        ">
            {WELCOME_DESCRIPTION}
        </div>
    </div>
    """


# -------------------------
# 4. SINGLE PHOTO VALIDATION
# -------------------------

def validate_uploaded_photo(photo):

    if photo is None:
        return False, "Please upload all three photographs."

    try:
        image = Image.open(photo)
        image.verify()

        image = Image.open(photo)

        if image.format not in ("JPEG", "PNG", "WEBP"):
            return False, "Please upload JPG, PNG or WEBP images."

        width, height = image.size

        if width < 300 or height < 300:
            return False, (
                "Photograph resolution must be at least "
                "300 × 300 pixels."
            )

        return True, "Photograph uploaded successfully."

    except Exception:
        return False, "Invalid image. Please upload another photograph."


# -------------------------
# 5. VALIDATE ALL THREE PHOTOS
# -------------------------

def validate_three_photos(photo1, photo2, photo3):

    photos = [photo1, photo2, photo3]

    for index, photo in enumerate(photos, start=1):

        valid, message = validate_uploaded_photo(photo)

        if not valid:
            return (
                False,
                f"Photo {index}: {message}"
            )

    return True, "All three photographs are ready for analysis."


# -------------------------
# 6. PHOTO UPLOAD INTERFACE
# -------------------------

def create_upload_interface():

    with gr.Column(elem_classes=["section-card"]):

        gr.Markdown("## Begin Your Personal Analysis")

        gr.Markdown(PHOTO_INSTRUCTIONS)

        photo1 = gr.Image(
            label="Photo 1 — Front View",
            type="filepath",
            sources=["upload"],
            height=280,
        )

        photo2 = gr.Image(
            label="Photo 2 — Natural View",
            type="filepath",
            sources=["upload"],
            height=280,
        )

        photo3 = gr.Image(
            label="Photo 3 — Additional View",
            type="filepath",
            sources=["upload"],
            height=280,
        )

        photo_status = gr.HTML(
            value=(
                "<div class='status-pending'>"
                "Please upload all three photographs."
                "</div>"
            )
        )

        analyse_button = gr.Button(
            "Analyse My Features",
            variant="primary",
            elem_classes=["primary-button"],
        )

    return (
        photo1,
        photo2,
        photo3,
        photo_status,
        analyse_button,
    )

# ============================================================
# SECTION 4 — THREE-PHOTO PERSONAL ANALYSIS ENGINE
# ============================================================

# -------------------------
# 1. IMAGE MEASUREMENT
# -------------------------

def measure_image_features(image_path):
    """
    Extract basic image statistics.

    These measurements describe the uploaded image.
    They are not a medical or definitive skin-tone assessment.
    """

    if not image_path:
        raise ValueError("A photograph is missing.")

    image = cv2.imread(str(image_path))

    if image is None:
        raise ValueError("Unable to read an uploaded photograph.")

    image = cv2.resize(image, (300, 300))

    hsv_image = cv2.cvtColor(
        image,
        cv2.COLOR_BGR2HSV
    )

    brightness = float(
        np.mean(hsv_image[:, :, 2])
    )

    saturation = float(
        np.mean(hsv_image[:, :, 1])
    )

    contrast = float(
        np.std(hsv_image[:, :, 2])
    )

    return {
        "brightness": round(brightness, 2),
        "saturation": round(saturation, 2),
        "contrast": round(contrast, 2),
    }


# -------------------------
# 2. CONSISTENCY SCORE
# -------------------------

def calculate_consistency_score(values):
    """
    Calculate a consistency indicator from 0 to 100.

    Lower variation between photographs produces
    a higher consistency score.

    This is an internal image-statistics indicator,
    not a validated beauty or skin assessment.
    """

    values = np.array(values, dtype=float)

    if len(values) < 2:
        return 0.0

    average = float(np.mean(values))

    if average <= 0:
        return 0.0

    variation = float(np.std(values)) / average

    score = 100 / (1 + (variation * 3))

    return round(
        max(0, min(100, score)),
        1
    )


# -------------------------
# 3. COLOUR FLEXIBILITY INDICATOR
# -------------------------

def calculate_color_flexibility(saturation_values):
    """
    Estimate saturation consistency across photographs.

    This is a photographic indicator only.
    It does not prove which clothing colours suit a person.
    """

    values = np.array(
        saturation_values,
        dtype=float
    )

    if len(values) < 2:
        return 0.0

    average = float(np.mean(values))

    if average <= 0:
        return 0.0

    variation = float(np.std(values)) / average

    rating = 100 / (1 + (variation * 2))

    return round(
        max(0, min(100, rating)),
        1
    )


# -------------------------
# 4. THREE-PHOTO ANALYSIS
# -------------------------

def analyze_three_photos(
    daylight_photo,
    indoor_photo,
    makeup_photo
):
    """
    Analyse all three customer photographs.

    Returns:
        Individual image measurements
        Tone Stability Score
        Contrast Stability Score
        Color Flexibility Rating
        Personalised observation data
    """

    photo_paths = {
        "daylight": daylight_photo,
        "indoor": indoor_photo,
        "makeup": makeup_photo,
    }

    measurements = {}

    # Measure each photograph separately.
    for photo_name, photo_path in photo_paths.items():

        measurements[photo_name] = (
            measure_image_features(photo_path)
        )

    brightness_values = [
        measurements[name]["brightness"]
        for name in photo_paths
    ]

    saturation_values = [
        measurements[name]["saturation"]
        for name in photo_paths
    ]

    contrast_values = [
        measurements[name]["contrast"]
        for name in photo_paths
    ]

    # Calculate the three original preview indicators.
    tone_stability = calculate_consistency_score(
        brightness_values
    )

    contrast_stability = calculate_consistency_score(
        contrast_values
    )

    color_flexibility = calculate_color_flexibility(
        saturation_values
    )

    # Identify differences between the photographs.
    observations = {
        "daylight_vs_indoor_brightness": round(
            abs(
                measurements["daylight"]["brightness"]
                - measurements["indoor"]["brightness"]
            ),
            2
        ),

        "daylight_vs_makeup_saturation": round(
            abs(
                measurements["daylight"]["saturation"]
                - measurements["makeup"]["saturation"]
            ),
            2
        ),

        "daylight_vs_makeup_contrast": round(
            abs(
                measurements["daylight"]["contrast"]
                - measurements["makeup"]["contrast"]
            ),
            2
        ),
    }

    result = {
        "tone_stability_score": tone_stability,

        "contrast_stability_score": contrast_stability,

        "color_flexibility_rating": color_flexibility,

        "photo_measurements": measurements,

        "photo_observations": observations,

        "analysis_method": (
            "Three-photo brightness, saturation "
            "and contrast consistency analysis"
        ),

        "interpretation_note": (
            "Photographic consistency indicators. "
            "Not a definitive skin undertone or "
            "personal colour suitability assessment."
        ),
    }

    logger.info(
        "Three-photo analysis completed successfully."
    )

    return result


logger.info("Three-photo analysis engine loaded.")



# ============================================================
# SECTION 5 — USER ID & PERSONALISED PREVIEW
# ============================================================

# -------------------------
# 1. USER ID GENERATION
# -------------------------

def generate_user_id():
    """
    Generate a unique customer ID.
    Example: HSP-IN-20261202-A1B2C3D4
    """

    date_part = datetime.now().strftime("%Y%m%d")
    unique_part = uuid.uuid4().hex[:8].upper()

    return f"HSP-IN-{date_part}-{unique_part}"


# -------------------------
# 2. PERSONAL RESULT INTERPRETATION
# -------------------------

def interpret_preview_result(feature_name, score):
    """
    Provide a cautious explanation of the measured
    photographic consistency indicator.
    """

    if score >= 80:
        level = "Higher consistency"
        explanation = (
            "The measured image values were relatively "
            "consistent across the three photographs."
        )

    elif score >= 60:
        level = "Moderate consistency"
        explanation = (
            "Some variation was observed between the "
            "photographs. Lighting, makeup or camera "
            "conditions may have contributed."
        )

    else:
        level = "Lower consistency"
        explanation = (
            "The measured values varied noticeably across "
            "the photographs. The conditions of the images "
            "may need to be considered before drawing "
            "personal style conclusions."
        )

    return {
        "feature": feature_name,
        "score": score,
        "level": level,
        "explanation": explanation,
    }


# -------------------------
# 3. BUILD CUSTOMER PREVIEW
# -------------------------

def build_personalised_preview(analysis):
    """
    Prepare three individual preview feature explanations.
    """

    preview = [
        interpret_preview_result(
            "Tone Stability Score",
            analysis["tone_stability_score"],
        ),
        interpret_preview_result(
            "Contrast Stability Score",
            analysis["contrast_stability_score"],
        ),
        interpret_preview_result(
            "Color Flexibility Rating",
            analysis["color_flexibility_rating"],
        ),
    ]

    return preview


# -------------------------
# 4. FORMAT PREVIEW FOR DISPLAY
# -------------------------

def format_preview_html(user_id, preview):
    """
    Display User ID and the three analysis indicators.
    """

    feature_cards = ""

    card_backgrounds = [
        PASTEL_COLORS["blush"],
        PASTEL_COLORS["lavender"],
        PASTEL_COLORS["sage"],
    ]

    for item, background in zip(
        preview,
        card_backgrounds
    ):

        feature_cards += f"""
        <div style="
            background:{background};
            border-radius:16px;
            padding:20px;
            margin:12px 0;
            border:1px solid {PASTEL_COLORS["border"]};
        ">
            <div style="
                font-size:13px;
                color:{PASTEL_COLORS["muted"]};
                font-weight:600;
            ">
                {item["feature"]}
            </div>

            <div style="
                font-size:30px;
                font-weight:700;
                color:{PASTEL_COLORS["heading"]};
                margin:8px 0;
            ">
                {item["score"]} / 100
            </div>

            <div style="
                font-size:14px;
                font-weight:600;
                color:{PASTEL_COLORS["heading"]};
            ">
                {item["level"]}
            </div>

            <div style="
                font-size:13px;
                line-height:1.7;
                color:{PASTEL_COLORS["body"]};
                margin-top:8px;
            ">
                {item["explanation"]}
            </div>
        </div>
        """

    return f"""
    <div class="section-card">

        <h2>Your Personal Analysis Preview</h2>

        <div style="
            background:{PASTEL_COLORS["cream"]};
            border-radius:12px;
            padding:15px;
            margin:15px 0;
        ">
            <div style="font-size:12px;color:#928792;">
                YOUR UNIQUE USER ID
            </div>

            <div style="
                font-size:19px;
                font-weight:700;
                color:{PASTEL_COLORS["heading"]};
                margin-top:5px;
            ">
                {user_id}
            </div>
        </div>

        <p>
            Your preliminary results from the three uploaded
            photographs are shown below.
        </p>

        {feature_cards}

        <p style="
            font-size:12px;
            color:{PASTEL_COLORS["muted"]};
            line-height:1.6;
        ">
            These scores describe photographic consistency.
            They are preliminary indicators and are not
            definitive skin-tone or personal colour assessments.
        </p>

    </div>
    """


# -------------------------
# 5. ANALYSE BUTTON HANDLER
# -------------------------

def run_customer_analysis(
    daylight_photo,
    indoor_photo,
    makeup_photo,
):
    """
    Main callback for the Analyse button.

    Returns:
        User ID
        Analysis JSON
        Preview HTML
        Status message
    """

    try:

        valid, message = validate_three_photos(
            daylight_photo,
            indoor_photo,
            makeup_photo,
        )

        if not valid:
            return (
                None,
                None,
                "",
                f"<div class='status-pending'>{message}</div>",
            )

        # Run the three-photo analysis.
        analysis = analyze_three_photos(
            daylight_photo,
            indoor_photo,
            makeup_photo,
        )

        # Generate a unique customer ID.
        user_id = generate_user_id()

        # Create the preview.
        preview = build_personalised_preview(
            analysis
        )

        # Keep the preview and analysis linked to the ID.
        customer_record = {
            "user_id": user_id,
            "created_at": datetime.now().isoformat(),
            "analysis": analysis,
            "preview": preview,
            "payment_status": "Pending",
            "report_status": "Locked",
        }

        preview_html = format_preview_html(
            user_id,
            preview,
        )

        status_html = (
            "<div class='status-success'>"
            "Analysis completed successfully. "
            "Your personal User ID has been generated."
            "</div>"
        )

        return (
            user_id,
            customer_record,
            preview_html,
            status_html,
        )

    except Exception as error:

        logger.exception("Customer analysis failed.")

        return (
            None,
            None,
            "",
            "<div class='status-pending'>"
            "Analysis could not be completed. "
            "Please check your photographs and try again."
            "</div>",
        )


logger.info("Personalised preview and User ID section loaded.")


# ============================================================
# SECTION 6 — INDIA PAYMENT CONFIGURATION & DISPLAY
# ============================================================

# -------------------------
# 1. INDIA PAYMENT SETTINGS
# -------------------------

INDIA_PRICE = 2499

INDIA_CURRENCY = "INR"

INDIA_CURRENCY_SYMBOL = "₹"

PAYMENT_STATUS_PENDING = "Pending"

PAYMENT_STATUS_VERIFIED = "Verified"

REPORT_STATUS_LOCKED = "Locked"

REPORT_STATUS_UNLOCKED = "Unlocked"


# -------------------------
# 2. GOOGLE SHEET SETTINGS
# -------------------------

INDIA_SPREADSHEET_ID = (
    "1fkdLex1_gzpVf6rdvvLsOI20PbufF36xqGzVIQSknt0"
)

INDIA_SHEET_NAME = "Form Responses"

INDIA_DRIVE_FOLDER_ID = (
    "1IXAaaGsyh761vf02ewsV82ClxJDrCzxy"
)


# -------------------------
# 3. GOOGLE FORM SETTINGS
# -------------------------

INDIA_PAYMENT_FORM_URL = (
    "https://docs.google.com/forms/d/e/"
    "1FAIpQLScSDSQvxZDpQ8its1bH8dIHyo7cZhRzWVa6x3yiJM7rqeaD6g/viewform"
)

INDIA_FORM_NAME_ENTRY_ID = "1872075759"

INDIA_FORM_USER_ID_ENTRY_ID = "42819703"


def create_india_payment_form_url(
    customer_name,
    user_id
):
    """Generate a customer-specific Google Form URL."""

    from urllib.parse import urlencode

    params = {
        f"entry.{INDIA_FORM_NAME_ENTRY_ID}": customer_name,
        f"entry.{INDIA_FORM_USER_ID_ENTRY_ID}": user_id,
    }

    return (
        INDIA_PAYMENT_FORM_URL
        + "?"
        + urlencode(params)
    )


# -------------------------
# 4. PAYMENT QR IMAGE
# -------------------------

def get_payment_qr_html():

    if not UPI_QR_PATH.exists():

        return """
        <div class="status-pending">
            Payment QR image is not available.
            Please contact support.
        </div>
        """

    try:

        with open(UPI_QR_PATH, "rb") as qr_file:

            encoded_qr = base64.b64encode(
                qr_file.read()
            ).decode("utf-8")

        return f"""
        <div style="text-align:center; padding:15px;">

            <img
                src="data:image/png;base64,{encoded_qr}"
                alt="India UPI Payment QR"
                style="
                    width:240px;
                    max-width:100%;
                    border-radius:15px;
                    background:white;
                    padding:10px;
                    border:1px solid #E9DDE2;
                "
            />

            <p style="
                font-size:13px;
                color:{PASTEL_COLORS["muted"]};
                margin-top:10px;
            ">
                Scan the QR code using your UPI application.
            </p>

        </div>
        """

    except Exception:

        logger.exception("Unable to load UPI QR.")

        return """
        <div class="status-pending">
            Unable to display payment QR.
        </div>
        """


# -------------------------
# 5. PAYMENT DISPLAY
# -------------------------

def create_payment_display(user_id):

    if not user_id:

        return """
        <div class="status-pending">
            Complete your analysis first to receive your
            payment instructions.
        </div>
        """

    qr_html = get_payment_qr_html()

    return f"""
    <div class="payment-card">

        <h2 style="
            font-family:Georgia,serif;
            color:{PASTEL_COLORS["heading"]};
        ">
            Complete Your Payment
        </h2>

        <p style="
            font-size:14px;
            color:{PASTEL_COLORS["body"]};
        ">
            Your personalised Haneul Studio Pro report
        </p>

        <div style="
            background:{PASTEL_COLORS["cream"]};
            border-radius:14px;
            padding:18px;
            margin:18px 0;
        ">

            <div style="
                font-size:13px;
                color:{PASTEL_COLORS["muted"]};
            ">
                INDIA PREMIUM REPORT PRICE
            </div>

            <div style="
                font-size:36px;
                font-weight:700;
                color:{PASTEL_COLORS["heading"]};
                margin-top:5px;
            ">
                ₹{INDIA_PRICE:,}
            </div>

        </div>

        {qr_html}

        <div style="
            font-size:12px;
            color:{PASTEL_COLORS["muted"]};
            margin-top:12px;
        ">
            User ID: {user_id}
        </div>

    </div>
    """


# -------------------------
# 6. PAYMENT FORM BUTTON URL
# -------------------------

def prepare_payment_form(customer_name, user_id):

    if not user_id:

        return None, (
            "Please complete your analysis before payment."
        )

    if not customer_name or not customer_name.strip():

        return None, (
            "Please enter your name before opening the payment form."
        )

    form_url = create_india_payment_form_url(
        customer_name.strip(),
        user_id,
    )

    return form_url, "Payment form is ready."


logger.info("India payment configuration loaded.")



# ============================================================
# SECTION 7 — INDIA GOOGLE SHEETS COLUMN MAPPING
# ============================================================

# IMPORTANT:
# Preserve the existing Google Sheet column order.
# Do not insert or rearrange columns.

INDIA_SHEET_HEADERS = [
    "Timestamp",                    # A
    "Email",                        # B
    "Full Name",                    # C
    "User ID",                      # D
    "Upload Payment Screenshot",    # E
    "Instagram ID(Optional)",       # F
    "Status",                       # G
    "Preview Results",              # H
    "Analysis JSON",                # I
    "Final Results",                # J
    "Report Sent",                  # K
    "Verification Time",            # L
    "Report File",                  # M
    "Email Sent",                   # N
]

# Column positions (1-based Google Sheets indexing)
INDIA_SHEET_COLUMNS = {
    "timestamp": 1,
    "email": 2,
    "full_name": 3,
    "user_id": 4,
    "payment_screenshot": 5,
    "instagram_id": 6,
    "status": 7,
    "preview_results": 8,
    "analysis_json": 9,
    "final_results": 10,
    "report_sent": 11,
    "verification_time": 12,
    "report_file": 13,
    "email_sent": 14,
}

# Google Sheets column letters
INDIA_SHEET_COLUMN_LETTERS = {
    "timestamp": "A",
    "email": "B",
    "full_name": "C",
    "user_id": "D",
    "payment_screenshot": "E",
    "instagram_id": "F",
    "status": "G",
    "preview_results": "H",
    "analysis_json": "I",
    "final_results": "J",
    "report_sent": "K",
    "verification_time": "L",
    "report_file": "M",
    "email_sent": "N",
}


# -------------------------
# 1. DEFAULT PAYMENT VALUES
# -------------------------

INDIA_DEFAULT_ROW_VALUES = {
    "status": "Pending",
    "preview_results": "",
    "analysis_json": "",
    "final_results": "",
    "report_sent": "No",
    "verification_time": "",
    "report_file": "",
    "email_sent": "No",
}


# -------------------------
# 2. PREVIEW RESULTS FORMAT
# -------------------------

def prepare_preview_results_text(analysis, preview):
    """
    Prepare readable preview results for Sheet column H.
    """

    lines = []

    for item in preview:
        lines.append(
            f'{item["feature"]}: '
            f'{item["score"]}/100 — '
            f'{item["level"]}'
        )

    return "\n".join(lines)


# -------------------------
# 3. ANALYSIS JSON FORMAT
# -------------------------

def prepare_analysis_json(analysis):
    """
    Prepare complete analysis data for Sheet column I.
    """

    return json.dumps(
        analysis,
        ensure_ascii=False,
        indent=2,
    )


# -------------------------
# 4. CUSTOMER RECORD STRUCTURE
# -------------------------

def prepare_customer_sheet_data(
    user_id,
    analysis,
    preview,
):
    """
    Prepare analysis information for later matching
    with the Google Form submission.

    This function does not write to Google Sheets.
    """

    return {
        "user_id": user_id,
        "preview_results": prepare_preview_results_text(
            analysis,
            preview,
        ),
        "analysis_json": prepare_analysis_json(
            analysis,
        ),
        "payment_status": "Pending",
        "report_status": "Locked",
        "report_sent": "No",
        "email_sent": "No",
    }


logger.info("India Google Sheets column mapping loaded.")



# ============================================================
# SECTION 8 — SECURE GOOGLE AUTHENTICATION
# ============================================================

from functools import lru_cache

from google.oauth2.service_account import Credentials
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


GOOGLE_SERVICE_ACCOUNT_ENV = "GOOGLE_SERVICE_ACCOUNT_JSON"

GOOGLE_SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive",
]


@lru_cache(maxsize=1)
def get_google_services():
    """
    Create authenticated Google Sheets and Drive API clients.

    The service-account JSON must be supplied through the
    GOOGLE_SERVICE_ACCOUNT_JSON environment variable.
    Never place the JSON key in the public GitHub repository.
    """

    service_account_json = os.getenv(GOOGLE_SERVICE_ACCOUNT_ENV)

    if not service_account_json:
        raise RuntimeError(
            "Google service-account credentials are missing. "
            "Set the GOOGLE_SERVICE_ACCOUNT_JSON environment secret."
        )

    try:
        service_account_info = json.loads(service_account_json)

        credentials = Credentials.from_service_account_info(
            service_account_info,
            scopes=GOOGLE_SCOPES,
        )

        sheets_service = build(
            "sheets",
            "v4",
            credentials=credentials,
            cache_discovery=False,
        )

        drive_service = build(
            "drive",
            "v3",
            credentials=credentials,
            cache_discovery=False,
        )

        logger.info("Google Sheets and Drive connections initialized.")

        return sheets_service, drive_service

    except (ValueError, TypeError, KeyError) as exc:
        logger.exception("Invalid Google service-account JSON.")
        raise RuntimeError(
            "The Google service-account JSON is invalid."
        ) from exc

    except Exception as exc:
        logger.exception("Google authentication failed.")
        raise RuntimeError(
            "Unable to authenticate with Google APIs. "
            "Check the service-account key and API permissions."
        ) from exc


def validate_india_sheet_headers(sheets_service):
    """
    Check that the existing Form Responses tab has the
    exact 14-column structure confirmed for this application.

    This function does not create, rename, or rearrange columns.
    """

    sheet_range = f"'{INDIA_SHEET_NAME}'!A1:N1"

    try:
        response = (
            sheets_service.spreadsheets()
            .values()
            .get(
                spreadsheetId=INDIA_SPREADSHEET_ID,
                range=sheet_range,
            )
            .execute()
        )

        rows = response.get("values", [])

        if not rows:
            raise RuntimeError(
                "The Google Sheet header row is empty."
            )

        actual_headers = rows[0]

        if actual_headers != INDIA_SHEET_HEADERS:
            raise RuntimeError(
                "The Google Sheet headers do not match the "
                "required 14-column structure. Please check "
                "the Form Responses tab without changing "
                "the application's column mapping."
            )

        logger.info("Google Sheet headers validated successfully.")
        return True

    except HttpError:
        logger.exception("Unable to read the Google Sheet.")
        raise


def find_customer_row_by_user_id(sheets_service, user_id):
    """
    Find a customer using the exact User ID in column D.

    Returns the 1-based Google Sheets row number.
    Returns None if no matching customer is found.
    Raises an error if duplicate User IDs are found.
    """

    if not user_id or not str(user_id).strip():
        raise ValueError("A valid User ID is required.")

    response = (
        sheets_service.spreadsheets()
        .values()
        .get(
            spreadsheetId=INDIA_SPREADSHEET_ID,
            range=f"'{INDIA_SHEET_NAME}'!D2:D",
        )
        .execute()
    )

    user_ids = response.get("values", [])

    matching_rows = [
        index + 2
        for index, row in enumerate(user_ids)
        if row and str(row[0]).strip() == str(user_id).strip()
    ]

    if len(matching_rows) > 1:
        raise RuntimeError(
            f"Duplicate User ID found in the Google Sheet: {user_id}"
        )

    return matching_rows[0] if matching_rows else None


def check_google_connection():
    """
    Test Google authentication and verify the expected sheet headers.
    Returns a status message suitable for the application interface.
    """

    try:
        sheets_service, _ = get_google_services()

        validate_india_sheet_headers(sheets_service)

        return (
            "<div class='status-success'>"
            "Google Sheets and Drive authentication is ready."
            "</div>"
        )

    except Exception as exc:
        logger.exception("Google connection test failed.")

        return (
            "<div class='status-error'>"
            "Google connection is not ready. "
            "Please check the application secrets and Google permissions."
            "</div>"
        )


logger.info("Section 8 loaded: secure Google authentication.")



# ============================================================
# SECTION 9 — SAVE PREVIEW RESULTS TO GOOGLE SHEETS
# ============================================================

def save_preview_to_customer_row(
    sheets_service,
    user_id: str,
    analysis: Dict[str, Any],
    preview: List[Dict[str, Any]],
):
    """
    Save the customer's preview and analysis JSON into:

    H = Preview Results
    I = Analysis JSON

    The customer's Google Form response must already exist
    in the Form Responses tab.

    The matching User ID is searched in column D.
    No other columns are modified.
    """

    if not user_id or not str(user_id).strip():
        raise ValueError("Customer User ID is missing.")

    if not isinstance(analysis, dict):
        raise ValueError("Analysis data must be a dictionary.")

    if not isinstance(preview, list):
        raise ValueError("Preview data must be a list.")

    # Confirm the expected sheet structure.
    validate_india_sheet_headers(sheets_service)

    # Find the Google Form response row by User ID.
    row_number = find_customer_row_by_user_id(
        sheets_service,
        user_id,
    )

    if row_number is None:
        raise LookupError(
            "No Google Form response was found for this User ID. "
            "The customer must submit the payment form first."
        )

    # Prepare the values using the Section 7 functions.
    preview_text = prepare_preview_results_text(
        analysis,
        preview,
    )

    analysis_json = prepare_analysis_json(analysis)

    # Write only columns H and I.
    target_range = (
        f"'{INDIA_SHEET_NAME}'!H{row_number}:I{row_number}"
    )

    values = [[preview_text, analysis_json]]

    try:
        response = (
            sheets_service.spreadsheets()
            .values()
            .update(
                spreadsheetId=INDIA_SPREADSHEET_ID,
                range=target_range,
                valueInputOption="RAW",
                body={
                    "values": values,
                },
            )
            .execute()
        )

        updated_cells = response.get("updatedCells", 0)

        if updated_cells != 2:
            raise RuntimeError(
                "Google Sheets did not confirm both preview fields."
            )

        logger.info(
            "Preview results saved for User ID %s in row %s.",
            user_id,
            row_number,
        )

        return {
            "success": True,
            "user_id": user_id,
            "row_number": row_number,
            "updated_range": target_range,
            "updated_cells": updated_cells,
        }

    except HttpError:
        logger.exception(
            "Google Sheets update failed for User ID %s.",
            user_id,
        )
        raise


def save_customer_preview(
    user_id: str,
    customer_record: Dict[str, Any],
):
    """
    Convenience function using the authenticated Google connection.

    Pass the customer_record created by run_customer_analysis().
    """

    if not isinstance(customer_record, dict):
        raise ValueError("Customer record is invalid.")

    if customer_record.get("user_id") != user_id:
        raise ValueError(
            "The User ID does not match the customer record."
        )

    analysis = customer_record.get("analysis")
    preview = customer_record.get("preview")

    if not analysis or preview is None:
        raise ValueError(
            "Customer analysis or preview data is missing."
        )

    sheets_service, _ = get_google_services()

    return save_preview_to_customer_row(
        sheets_service=sheets_service,
        user_id=user_id,
        analysis=analysis,
        preview=preview,
    )


logger.info("Section 9 loaded: Google Sheets preview saving.")





# ============================================================
# SECTION 10 — SAVE PENDING ANALYSIS PRIVATELY IN GOOGLE DRIVE
# ============================================================

from googleapiclient.http import MediaIoBaseUpload


def save_pending_analysis_to_drive(
    user_id: str,
    customer_record: Dict[str, Any],
):
    """
    Save the customer's analysis and preview as a private JSON file
    in the configured Google Drive folder.

    The file is used by the Google Form submission trigger.
    It is not a customer-facing report.
    """

    if not user_id or not str(user_id).strip():
        raise ValueError("Customer User ID is required.")

    if not isinstance(customer_record, dict):
        raise ValueError("Customer record is invalid.")

    if customer_record.get("user_id") != user_id:
        raise ValueError("User ID does not match the customer record.")

    analysis = customer_record.get("analysis")
    preview = customer_record.get("preview")

    if not isinstance(analysis, dict) or not isinstance(preview, list):
        raise ValueError("Customer analysis or preview is missing.")

    # Prepare the exact content needed after payment form submission.
    pending_data = {
        "user_id": user_id,
        "created_at": customer_record.get("created_at"),
        "analysis": analysis,
        "preview": preview,
        "preview_results": prepare_preview_results_text(
            analysis,
            preview,
        ),
        "analysis_json": prepare_analysis_json(analysis),
    }

    json_content = json.dumps(
        pending_data,
        ensure_ascii=False,
        indent=2,
    )

    file_name = f"HSP_PENDING_{user_id}.json"

    sheets_service, drive_service = get_google_services()

    # Check whether a pending file already exists for this User ID.
    query = (
        f"'{INDIA_DRIVE_FOLDER_ID}' in parents "
        f"and name = '{file_name}' "
        "and trashed = false"
    )

    existing = (
        drive_service.files()
        .list(
            q=query,
            fields="files(id,name)",
            pageSize=10,
        )
        .execute()
        .get("files", [])
    )

    media = MediaIoBaseUpload(
        io.BytesIO(json_content.encode("utf-8")),
        mimetype="application/json",
        resumable=False,
    )

    if len(existing) > 1:
        raise RuntimeError(
            "Multiple pending files exist for this User ID. "
            "Please resolve the duplicate files in Google Drive."
        )

    if existing:
        file_id = existing[0]["id"]

        drive_service.files().update(
            fileId=file_id,
            media_body=media,
        ).execute()

        logger.info(
            "Updated pending analysis file for User ID %s.",
            user_id,
        )

    else:
        metadata = {
            "name": file_name,
            "mimeType": "application/json",
            "parents": [INDIA_DRIVE_FOLDER_ID],
            "appProperties": {
                "haneul_user_id": user_id,
                "haneul_file_type": "pending_analysis",
            },
        }

        created_file = (
            drive_service.files()
            .create(
                body=metadata,
                media_body=media,
                fields="id,name",
            )
            .execute()
        )

        file_id = created_file["id"]

        logger.info(
            "Saved pending analysis file for User ID %s.",
            user_id,
        )

    return {
        "success": True,
        "user_id": user_id,
        "drive_file_id": file_id,
        "file_name": file_name,
    }


logger.info("Section 10 loaded: private pending analysis storage.")




# ============================================================
# SECTION 12 — MANUAL PAYMENT VERIFICATION
# & SECURE PREMIUM REPORT UNLOCK
# ============================================================


# -------------------------
# 1. PAYMENT STATUS SETTINGS
# -------------------------

INDIA_VERIFIED_STATUS = "Verified"

INDIA_PENDING_STATUS = "Pending"

INDIA_LOCKED_STATUS = "Locked"

INDIA_UNLOCKED_STATUS = "Unlocked"


# -------------------------
# 2. GET CUSTOMER PAYMENT RECORD
# -------------------------

def get_customer_payment_record(user_id: str):
    """
    Retrieve the customer's payment status and analysis
    from the existing Google Sheet.

    User ID is matched against column D.

    Reads:
        G = Payment Status
        H = Preview Results
        I = Analysis JSON

    Does not modify the spreadsheet.
    """

    if not user_id or not str(user_id).strip():
        raise ValueError("A valid User ID is required.")

    user_id = str(user_id).strip()

    sheets_service, _ = get_google_services()

    # Validate the existing spreadsheet structure.
    validate_india_sheet_headers(sheets_service)

    # Find the exact customer row.
    row_number = find_customer_row_by_user_id(
        sheets_service,
        user_id,
    )

    if row_number is None:

        return {
            "found": False,
            "user_id": user_id,
            "row_number": None,
            "payment_status": "Not Submitted",
            "report_status": INDIA_LOCKED_STATUS,
            "is_verified": False,
            "is_unlocked": False,
            "analysis_json": None,
        }

    # Read columns G, H and I.
    target_range = (
        f"'{INDIA_SHEET_NAME}'!G{row_number}:I{row_number}"
    )

    response = (
        sheets_service.spreadsheets()
        .values()
        .get(
            spreadsheetId=INDIA_SPREADSHEET_ID,
            range=target_range,
        )
        .execute()
    )

    rows = response.get("values", [])

    values = rows[0] if rows else []

    payment_status = (
        str(values[0]).strip()
        if len(values) > 0
        else INDIA_PENDING_STATUS
    )

    preview_results = (
        str(values[1])
        if len(values) > 1
        else ""
    )

    analysis_json = (
        str(values[2])
        if len(values) > 2
        else ""
    )

    # Only the manually verified status authorizes access.
    is_verified = (
        payment_status.casefold()
        == INDIA_VERIFIED_STATUS.casefold()
    )

    return {
        "found": True,
        "user_id": user_id,
        "row_number": row_number,
        "payment_status": payment_status,
        "report_status": (
            INDIA_UNLOCKED_STATUS
            if is_verified
            else INDIA_LOCKED_STATUS
        ),
        "is_verified": is_verified,
        "is_unlocked": is_verified,
        "preview_results": preview_results,
        "analysis_json": analysis_json,
    }


# -------------------------
# 3. VERIFY PREMIUM REPORT ACCESS
# -------------------------

def verify_premium_report_access(user_id: str):
    """
    Check whether the customer is authorised
    to access the premium report.

    Access is granted only when column G is Verified.
    """

    try:

        customer = get_customer_payment_record(
            user_id
        )

        if not customer["found"]:

            return {
                "success": False,
                "verified": False,
                "unlocked": False,
                "status": "Not Submitted",
                "message": (
                    "Your payment form submission "
                    "has not been found."
                ),
            }

        if not customer["is_verified"]:

            return {
                "success": True,
                "verified": False,
                "unlocked": False,
                "status": customer["payment_status"],
                "message": (
                    "Your payment is awaiting manual "
                    "verification. Your premium report "
                    "remains locked."
                ),
            }

        return {
            "success": True,
            "verified": True,
            "unlocked": True,
            "status": INDIA_VERIFIED_STATUS,
            "message": (
                "Your payment has been verified. "
                "Your premium report is now available."
            ),
        }

    except Exception:

        logger.exception(
            "Premium access verification failed."
        )

        return {
            "success": False,
            "verified": False,
            "unlocked": False,
            "status": "Verification Error",
            "message": (
                "Unable to verify your payment currently. "
                "Please try again later."
            ),
        }


# -------------------------
# 4. SECURELY RETRIEVE VERIFIED ANALYSIS
# -------------------------

def get_verified_customer_analysis(user_id: str):
    """
    Retrieve analysis data for premium report generation.

    IMPORTANT:
    This function independently checks Google Sheets
    before returning analysis data.

    Never rely on browser-side unlock status.
    """

    customer = get_customer_payment_record(
        user_id
    )

    if not customer["found"]:

        raise PermissionError(
            "Customer record not found. "
            "Premium report access is denied."
        )

    if not customer["is_verified"]:

        raise PermissionError(
            "Payment has not been manually verified. "
            "Premium report access is denied."
        )

    analysis_json = customer.get(
        "analysis_json"
    )

    if not analysis_json:

        raise RuntimeError(
            "Verified customer analysis is missing "
            "from Google Sheets."
        )

    try:

        analysis = json.loads(
            analysis_json
        )

    except json.JSONDecodeError as exc:

        logger.exception(
            "Customer analysis JSON is invalid."
        )

        raise RuntimeError(
            "Unable to read the customer's analysis data."
        ) from exc

    if not isinstance(analysis, dict):

        raise RuntimeError(
            "Customer analysis has an invalid data structure."
        )

    logger.info(
        "Verified premium analysis access for User ID %s.",
        user_id,
    )

    return analysis


# -------------------------
# 5. CUSTOMER PAYMENT STATUS DISPLAY
# -------------------------

def create_payment_status_display(user_id):
    """
    Display the customer's current payment status.
    """

    if not user_id:

        return """
        <div class="status-pending">
            Please complete your analysis first.
        </div>
        """

    result = verify_premium_report_access(
        user_id
    )

    if result["unlocked"]:

        return """
        <div class="status-success">
            <strong>Payment Verified</strong><br>
            Your premium report is unlocked.
            You can proceed to generate your report.
        </div>
        """

    return f"""
    <div class="status-pending">
        <strong>Payment Status: {result["status"]}</strong><br>
        {result["message"]}
    </div>
    """


# -------------------------
# 6. PREMIUM REPORT ACCESS GUARD
# -------------------------

def require_premium_access(user_id: str):
    """
    Final security gate for premium report generation.

    Call this function immediately before generating
    or delivering the premium PDF.
    """

    analysis = get_verified_customer_analysis(
        user_id
    )

    logger.info(
        "Premium report generation authorised for %s.",
        user_id,
    )

    return analysis


logger.info(
    "Section 12 loaded: manual payment verification "
    "and secure premium report access."
)



# ============================================================
# SECTION 13 — CONNECT CUSTOMER ANALYSIS TO GOOGLE DRIVE
# ============================================================

def run_customer_analysis_with_drive(
    daylight_photo,
    indoor_photo,
    makeup_photo
):
    """
    Runs the existing customer analysis and securely saves
    the pending analysis JSON to Google Drive.

    Payment should only proceed if Drive storage succeeds.
    """

    try:
        # Step 1: Run the existing analysis function
        result = run_customer_analysis(
            daylight_photo,
            indoor_photo,
            makeup_photo
        )

        if not isinstance(result, tuple) or len(result) != 4:
            raise RuntimeError(
                "Unexpected response from customer analysis."
            )

        user_id, customer_record, preview_html, status_html = result

        # Step 2: Stop if analysis did not produce a valid record
        if not user_id or not isinstance(customer_record, dict):
            return (
                None,
                None,
                preview_html or "",
                """
                <div class="status-error">
                    Analysis could not be completed.
                    Please try again.
                </div>
                """
            )

        # Step 3: Save the pending analysis to Google Drive
        storage_result = save_pending_analysis_to_drive(
            user_id,
            customer_record
        )

        if (
            not isinstance(storage_result, dict)
            or not storage_result.get("success")
        ):
            raise RuntimeError(
                "Pending analysis could not be saved."
            )

        # Step 4: Record storage status in the server-side record
        customer_record["pending_storage_status"] = "Saved"
        customer_record["pending_drive_file_id"] = (
            storage_result.get("drive_file_id")
        )

        logger.info(
            "Pending analysis successfully saved for User ID: %s",
            user_id
        )

        # Step 5: Return the original analysis outputs
        drive_status_html = """
        <div class="status-success">
            Your preliminary analysis has been saved securely.
            Your User ID is ready for the payment step.
        </div>
        """

        return (
            user_id,
            customer_record,
            preview_html,
            drive_status_html
        )

    except Exception:
        logger.exception(
            "Analysis-to-Drive workflow failed."
        )

        return (
            None,
            None,
            "",
            """
            <div class="status-error">
                We could not securely save your analysis.
                Please try again later.
            </div>
            """
        )


logger.info(
    "Section 13 loaded: analysis connected to private Google Drive storage."
)




# ============================================================
# SECTION 14 — CUSTOMER PAYMENT STEP
# ============================================================

def create_customer_payment_step(customer_name, user_id):
    """
    Creates the customer-facing payment instructions.

    Displays the UPI payment information and provides the
    Google Form link containing the customer's User ID.
    """

    import html as html_lib

    try:
        if not user_id or not isinstance(user_id, str):
            raise ValueError("A valid User ID is required.")

        customer_name = (
            str(customer_name).strip()
            if customer_name
            else "Customer"
        )

        safe_name = html_lib.escape(customer_name)
        safe_user_id = html_lib.escape(user_id)

        # Generate the Google Form URL with the customer's User ID
        form_url = create_india_payment_form_url(
            customer_name,
            user_id
        )

        if not form_url:
            raise RuntimeError("Payment form link could not be created.")

        safe_form_url = html_lib.escape(
            str(form_url),
            quote=True
        )

        # Generate the existing UPI payment display
        upi_payment_html = create_payment_display(user_id)

        # Build the customer payment instructions
        payment_html = f"""
        <div class="payment-container">

            <h2>Complete Your Payment</h2>

            <p>Hello <strong>{safe_name}</strong>,</p>

            <p>
                Your preliminary analysis has been saved.
                Please complete the payment to proceed with
                your premium report.
            </p>

            <div class="payment-amount">
                <span>Payment Amount</span>
                <h2>₹{INDIA_PRICE:,}</h2>
            </div>

            <div class="payment-user-id">
                <strong>Your User ID:</strong>
                <div>{safe_user_id}</div>
                <p>
                    Keep this User ID safe. You will need it
                    when submitting your payment screenshot.
                </p>
            </div>

            <div class="upi-payment-section">
                {upi_payment_html}
            </div>

            <div class="payment-form-section">
                <h3>After Making Payment</h3>

                <p>
                    Open the payment submission form below.
                    Enter your User ID exactly as displayed
                    and upload your payment screenshot.
                </p>

                <a
                    href="{safe_form_url}"
                    target="_blank"
                    rel="noopener noreferrer"
                    class="payment-form-button"
                >
                    Submit Payment Details
                </a>
            </div>

            <p class="payment-note">
                Your premium report will remain locked until
                your payment has been manually verified.
            </p>

        </div>
        """

        return payment_html

    except Exception:
        logger.exception(
            "Could not prepare payment step for User ID: %s",
            user_id
        )

        return """
        <div class="status-error">
            We could not prepare your payment instructions.
            Please contact support before making another payment.
        </div>
        """


logger.info(
    "Section 14 loaded: customer payment instructions."
)




# ============================================================
# SECTION 15 — PREMIUM REPORT CONTENT BUILDER
# ============================================================

def build_premium_report_content(analysis, user_id):
    """
    Organises the customer's analysis into structured
    premium report content for the PDF generation section.

    This report describes image-based observations only.
    It does not claim to determine exact skin tone or
    provide a definitive colour-season diagnosis.
    """

    if not isinstance(analysis, dict):
        raise ValueError("A valid analysis record is required.")

    if not user_id or not isinstance(user_id, str):
        raise ValueError("A valid User ID is required.")

    def format_metric(value, suffix=""):
        if value is None:
            return "Not available"

        if isinstance(value, (int, float)):
            return f"{value:.1f}{suffix}"

        return str(value)

    def format_observations(observations):
        if isinstance(observations, dict):
            return [
                {
                    "label": str(key).replace("_", " ").title(),
                    "value": str(value)
                }
                for key, value in observations.items()
            ]

        if isinstance(observations, list):
            return [
                {
                    "label": f"Observation {index + 1}",
                    "value": str(value)
                }
                for index, value in enumerate(observations)
            ]

        if observations:
            return [
                {
                    "label": "Observation",
                    "value": str(observations)
                }
            ]

        return []

    # Retrieve the existing analysis measurements
    photo_measurements = analysis.get(
        "photo_measurements", {}
    )

    if not isinstance(photo_measurements, dict):
        photo_measurements = {}

    photo_labels = {
        "daylight": "Front View / Daylight",
        "indoor": "Natural View / Indoor",
        "makeup": "Additional View"
    }

    photo_sections = []

    for photo_key, photo_label in photo_labels.items():
        measurements = photo_measurements.get(photo_key, {})

        if not isinstance(measurements, dict):
            measurements = {}

        photo_sections.append({
            "photo": photo_label,
            "brightness": format_metric(
                measurements.get("brightness")
            ),
            "saturation": format_metric(
                measurements.get("saturation")
            ),
            "contrast": format_metric(
                measurements.get("contrast")
            )
        })

    # Create the report structure
    report = {
        "title": "Haneul Studio Pro — Premium Analysis Report",
        "user_id": user_id,
        "generated_at": datetime.now().strftime(
            "%d %B %Y, %I:%M %p"
        ),

        "sections": [
            {
                "heading": "1. Your Analysis Overview",
                "content": (
                    "This report presents image-based observations "
                    "from the photographs submitted for analysis. "
                    "Results may be influenced by lighting, camera "
                    "settings, image quality and makeup."
                )
            },
            {
                "heading": "2. Tone Stability Indicator",
                "content": format_metric(
                    analysis.get("tone_stability_score")
                )
            },
            {
                "heading": "3. Contrast Stability Indicator",
                "content": format_metric(
                    analysis.get("contrast_stability_score")
                )
            },
            {
                "heading": "4. Colour Flexibility Indicator",
                "content": format_metric(
                    analysis.get("color_flexibility_rating")
                )
            },
            {
                "heading": "5. Photo-by-Photo Measurements",
                "content": photo_sections
            },
            {
                "heading": "6. Photo Observations",
                "content": format_observations(
                    analysis.get("photo_observations")
                )
            },
            {
                "heading": "7. Analysis Method",
                "content": str(
                    analysis.get(
                        "analysis_method",
                        "Image-based statistical analysis"
                    )
                )
            },
            {
                "heading": "8. Interpretation Notes",
                "content": str(
                    analysis.get(
                        "interpretation_note",
                        "These observations are indicative, "
                        "not a definitive personal colour diagnosis."
                    )
                )
            }
        ],

        "disclaimer": (
            "This report is based on statistical measurements "
            "of the submitted photographs. Results are affected "
            "by lighting, camera processing, image quality and "
            "other photographic conditions. They should not be "
            "treated as a definitive assessment of skin tone, "
            "undertone, health or personal colour season."
        )
    }

    return report


logger.info(
    "Section 15 loaded: structured premium report content builder."
)



# ============================================================
# SECTION 16 — VERIFIED PREMIUM PDF GENERATION
# ============================================================

def generate_verified_premium_pdf(user_id):
    """
    Generates a premium PDF only after checking payment
    verification directly against Google Sheets.

    The analysis is retrieved from the verified server-side
    customer record, not from browser-submitted data.
    """

    import os
    import re
    import tempfile

    from xml.sax.saxutils import escape

    from reportlab.lib import colors
    from reportlab.lib.enums import TA_CENTER
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.units import mm
    from reportlab.platypus import (
        SimpleDocTemplate,
        Paragraph,
        Spacer,
        Table,
        TableStyle,
        KeepTogether
    )

    # --------------------------------------------------------
    # STEP 1 — VERIFY PAYMENT BEFORE GENERATING ANY PDF
    # --------------------------------------------------------

    # This function checks Google Sheets column G.
    # It raises PermissionError unless payment is verified.
    analysis = require_premium_access(user_id)

    # --------------------------------------------------------
    # STEP 2 — BUILD THE REPORT CONTENT
    # --------------------------------------------------------

    report = build_premium_report_content(
        analysis,
        user_id
    )

    # --------------------------------------------------------
    # STEP 3 — CREATE A TEMPORARY PDF FILE
    # --------------------------------------------------------

    safe_user_id = re.sub(
        r"[^A-Za-z0-9_-]",
        "_",
        user_id
    )

    file_descriptor, pdf_path = tempfile.mkstemp(
        prefix=f"HSP_{safe_user_id}_",
        suffix=".pdf"
    )

    os.close(file_descriptor)

    # --------------------------------------------------------
    # STEP 4 — SET UP PDF DOCUMENT AND STYLES
    # --------------------------------------------------------

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "HaneulTitle",
        parent=styles["Title"],
        fontName="Helvetica-Bold",
        fontSize=20,
        leading=25,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#6D5B7B"),
        spaceAfter=8 * mm
    )

    subtitle_style = ParagraphStyle(
        "HaneulSubtitle",
        parent=styles["Normal"],
        fontSize=9,
        leading=14,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#777777"),
        spaceAfter=5 * mm
    )

    heading_style = ParagraphStyle(
        "HaneulHeading",
        parent=styles["Heading2"],
        fontName="Helvetica-Bold",
        fontSize=12,
        leading=16,
        textColor=colors.HexColor("#6D5B7B"),
        spaceBefore=5 * mm,
        spaceAfter=2 * mm
    )

    body_style = ParagraphStyle(
        "HaneulBody",
        parent=styles["BodyText"],
        fontSize=9,
        leading=14,
        textColor=colors.HexColor("#333333"),
        spaceAfter=3 * mm
    )

    small_style = ParagraphStyle(
        "HaneulSmall",
        parent=styles["BodyText"],
        fontSize=8,
        leading=11,
        textColor=colors.HexColor("#666666")
    )

    disclaimer_style = ParagraphStyle(
        "HaneulDisclaimer",
        parent=small_style,
        fontSize=8,
        leading=12,
        borderColor=colors.HexColor("#DDD5E5"),
        borderWidth=0.6,
        borderPadding=8,
        spaceBefore=4 * mm
    )

    document = SimpleDocTemplate(
        pdf_path,
        pagesize=A4,
        rightMargin=19 * mm,
        leftMargin=19 * mm,
        topMargin=20 * mm,
        bottomMargin=20 * mm,
        title=report["title"],
        author="Haneul Studio Pro"
    )

    story = []

    # --------------------------------------------------------
    # STEP 5 — REPORT COVER INFORMATION
    # --------------------------------------------------------

    story.append(
        Paragraph(
            escape(report["title"]),
            title_style
        )
    )

    story.append(
        Paragraph(
            "PERSONALISED IMAGE ANALYSIS",
            subtitle_style
        )
    )

    story.append(
        Paragraph(
            f"<b>Customer User ID:</b> {escape(report['user_id'])}",
            body_style
        )
    )

    story.append(
        Paragraph(
            f"<b>Report Generated:</b> {escape(report['generated_at'])}",
            body_style
        )
    )

    story.append(Spacer(1, 4 * mm))

    # --------------------------------------------------------
    # STEP 6 — ADD EACH REPORT SECTION
    # --------------------------------------------------------

    for section in report.get("sections", []):

        heading = escape(str(section.get("heading", "")))
        content = section.get("content", "")

        section_elements = [
            Paragraph(heading, heading_style)
        ]

        # Photo measurement tables
        if (
            isinstance(content, list)
            and content
            and isinstance(content[0], dict)
            and "photo" in content[0]
        ):
            table_data = [
                [
                    "Photo",
                    "Brightness",
                    "Saturation",
                    "Contrast"
                ]
            ]

            for item in content:
                table_data.append([
                    str(item.get("photo", "")),
                    str(item.get("brightness", "")),
                    str(item.get("saturation", "")),
                    str(item.get("contrast", ""))
                ])

            measurement_table = Table(
                table_data,
                colWidths=[
                    52 * mm,
                    32 * mm,
                    32 * mm,
                    32 * mm
                ],
                repeatRows=1
            )

            measurement_table.setStyle(
                TableStyle([
                    (
                        "BACKGROUND",
                        (0, 0),
                        (-1, 0),
                        colors.HexColor("#EDE5F2")
                    ),
                    (
                        "TEXTCOLOR",
                        (0, 0),
                        (-1, 0),
                        colors.HexColor("#574765")
                    ),
                    (
                        "FONTNAME",
                        (0, 0),
                        (-1, 0),
                        "Helvetica-Bold"
                    ),
                    (
                        "FONTNAME",
                        (0, 1),
                        (-1, -1),
                        "Helvetica"
                    ),
                    ("FONTSIZE", (0, 0), (-1, -1), 8),
                    ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#D9D2DF")),
                    ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                    ("TOPPADDING", (0, 0), (-1, -1), 7),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
                ])
            )

            section_elements.append(measurement_table)

        # Photo observations
        elif isinstance(content, list) and content:

            for item in content:
                if isinstance(item, dict):
                    label = escape(str(item.get("label", "Observation")))
                    value = escape(str(item.get("value", "")))

                    section_elements.append(
                        Paragraph(
                            f"<b>{label}:</b> {value}",
                            body_style
                        )
                    )
                else:
                    section_elements.append(
                        Paragraph(
                            escape(str(item)),
                            body_style
                        )
                    )

        # Ordinary text content
        else:
            section_elements.append(
                Paragraph(
                    escape(str(content)).replace("\n", "<br/>"),
                    body_style
                )
            )

        story.append(
            KeepTogether(section_elements)
        )

    # --------------------------------------------------------
    # STEP 7 — ADD DISCLAIMER
    # --------------------------------------------------------

    story.append(Spacer(1, 5 * mm))

    story.append(
        Paragraph(
            "<b>Important Information</b><br/>"
            + escape(report["disclaimer"]),
            disclaimer_style
        )
    )

    # --------------------------------------------------------
    # STEP 8 — ADD PAGE NUMBERS AND BUILD PDF
    # --------------------------------------------------------

    def add_page_number(canvas, doc):
        canvas.saveState()

        canvas.setFont("Helvetica", 8)
        canvas.setFillColor(
            colors.HexColor("#888888")
        )

        canvas.drawString(
            19 * mm,
            11 * mm,
            "Haneul Studio Pro"
        )

        canvas.drawRightString(
            A4[0] - 19 * mm,
            11 * mm,
            f"Page {doc.page}"
        )

        canvas.restoreState()

    try:
        document.build(
            story,
            onFirstPage=add_page_number,
            onLaterPages=add_page_number
        )

        if not os.path.isfile(pdf_path) or os.path.getsize(pdf_path) == 0:
            raise RuntimeError("PDF file was not created successfully.")

        logger.info(
            "Verified premium PDF generated for User ID: %s",
            user_id
        )

        return pdf_path

    except Exception:
        # Remove an incomplete PDF if generation fails.
        if os.path.exists(pdf_path):
            os.remove(pdf_path)

        logger.exception(
            "Premium PDF generation failed for User ID: %s",
            user_id
        )

        raise


logger.info(
    "Section 16 loaded: verified premium PDF generation."
)




# ============================================================
# SECTION 17 — SECURE PREMIUM REPORT DOWNLOAD HANDLER
# ============================================================

def download_verified_report(user_id):
    """
    Creates a fresh premium PDF after rechecking payment
    verification on the server.

    Returns:
        pdf_path: File path for the Gradio File component.
        status_html: Customer-facing status message.
    """

    import html as html_lib

    try:
        if not user_id or not isinstance(user_id, str):
            return (
                None,
                """
                <div class="status-error">
                    Please provide a valid User ID.
                </div>
                """
            )

        # Generate the PDF.
        # Section 16 checks Google Sheets verification again
        # immediately before report generation.
        pdf_path = generate_verified_premium_pdf(user_id)

        if not pdf_path:
            raise RuntimeError("The report file was not generated.")

        logger.info(
            "Verified report download prepared for User ID: %s",
            user_id
        )

        return (
            pdf_path,
            """
            <div class="status-success">
                Your premium report is ready.
                Use the download control to save your PDF.
            </div>
            """
        )

    except PermissionError:
        logger.warning(
            "Unauthorised report download attempt for User ID: %s",
            user_id
        )

        return (
            None,
            """
            <div class="status-pending">
                Your payment has not yet been verified.
                Your premium report is still locked.
                Please check again after verification.
            </div>
            """
        )

    except Exception:
        logger.exception(
            "Report download failed for User ID: %s",
            user_id
        )

        return (
            None,
            """
            <div class="status-error">
                We could not prepare your report right now.
                Please try again later.
            </div>
            """
        )


logger.info(
    "Section 17 loaded: secure premium report download handler."
)



# ============================================================
# SECTION 18 — COMPLETE GRADIO CUSTOMER INTERFACE
# ============================================================


# -------------------------
# 1. MAIN ANALYSIS CALLBACK
# -------------------------

def handle_analysis_and_payment(
    customer_name,
    photo1,
    photo2,
    photo3
):
    """
    Runs analysis, saves pending data to Google Drive,
    and prepares the customer's payment instructions.
    """

    if not customer_name or not customer_name.strip():
        return (
            None,
            None,
            "",
            """
            <div class="status-pending">
                Please enter your name before starting the analysis.
            </div>
            """,
            ""
        )

    # Run analysis and save it to Google Drive.
    user_id, customer_record, preview_html, status_html = (
        run_customer_analysis_with_drive(
            photo1,
            photo2,
            photo3
        )
    )

    # Do not prepare payment if analysis or Drive storage failed.
    if not user_id or not customer_record:
        return (
            None,
            None,
            preview_html or "",
            status_html or "",
            ""
        )

    # Prepare the customer's payment instructions.
    payment_html = create_customer_payment_step(
        customer_name.strip(),
        user_id
    )

    return (
        user_id,
        customer_record,
        preview_html,
        status_html,
        payment_html
    )


# -------------------------
# 2. PAYMENT STATUS CALLBACK
# -------------------------

def refresh_customer_payment_status(user_id):
    """
    Refresh payment status directly from Google Sheets.
    """

    if not user_id:
        return """
        <div class="status-pending">
            Complete your analysis first.
        </div>
        """

    return create_payment_status_display(user_id)


# -------------------------
# 3. REPORT DOWNLOAD CALLBACK
# -------------------------

def handle_report_download(user_id):
    """
    Generate and return the verified customer's PDF.
    """

    if not user_id:
        return (
            None,
            """
            <div class="status-pending">
                Please complete your analysis first.
            </div>
            """
        )

    return download_verified_report(user_id)


# ============================================================
# 4. BUILD THE GRADIO APPLICATION
# ============================================================

with gr.Blocks(
    title=APP_TITLE,
    css=PREMIUM_CSS
) as demo:

    # Server-side session state.
    # These values are not displayed as editable customer inputs.
    customer_user_id = gr.State(value=None)

    customer_record_state = gr.State(value=None)

    # -------------------------
    # WELCOME SCREEN
    # -------------------------

    gr.HTML(
        value=create_welcome_screen()
    )

    gr.Markdown(
        """
        <div style="text-align:center; margin:20px 0;">
            <h2>Begin Your Personal Analysis</h2>
            <p>
                Follow the steps below to receive your
                personalised Haneul Studio Pro report.
            </p>
        </div>
        """
    )

    # -------------------------
    # CUSTOMER DETAILS
    # -------------------------

    with gr.Column(elem_classes=["section-card"]):

        gr.Markdown("## Your Details")

        customer_name_input = gr.Textbox(
            label="Your Full Name",
            placeholder="Enter your full name",
            max_lines=1
        )

    # -------------------------
    # PHOTO UPLOAD SECTION
    # -------------------------

    (
        photo1_input,
        photo2_input,
        photo3_input,
        photo_upload_status,
        analyse_button,
    ) = create_upload_interface()

    # -------------------------
    # ANALYSIS RESULTS
    # -------------------------

    with gr.Column(elem_classes=["section-card"]):

        gr.Markdown("## Your Preliminary Results")

        analysis_status_output = gr.HTML(
            value=""
        )

        preview_output = gr.HTML(
            value=""
        )

    # -------------------------
    # PAYMENT INSTRUCTIONS
    # -------------------------

    with gr.Column(elem_classes=["section-card"]):

        gr.Markdown("## Payment Instructions")

        payment_instructions_output = gr.HTML(
            value="""
            <div class="status-pending">
                Complete your photo analysis to receive
                your payment instructions.
            </div>
            """
        )

    # -------------------------
    # PAYMENT VERIFICATION
    # -------------------------

    with gr.Column(elem_classes=["section-card"]):

        gr.Markdown("## Payment Verification")

        gr.Markdown(
            """
            After submitting your payment screenshot through
            the Google Form, our team will manually verify
            your payment.

            Use the button below to check your latest status.
            """
        )

        payment_status_button = gr.Button(
            "Check My Payment Status",
            variant="secondary"
        )

        payment_status_output = gr.HTML(
            value="""
            <div class="status-pending">
                Your payment status has not been checked yet.
            </div>
            """
        )

    # -------------------------
    # PREMIUM REPORT DOWNLOAD
    # -------------------------

    with gr.Column(elem_classes=["section-card"]):

        gr.Markdown("## Your Premium Report")

        gr.Markdown(
            """
            Once your payment has been manually verified,
            you can generate and download your premium PDF report.
            """
        )

        download_button = gr.Button(
            "Generate My Premium Report",
            variant="primary",
            elem_classes=["primary-button"]
        )

        report_download_output = gr.File(
            label="Your Premium PDF Report",
            interactive=False
        )

        report_download_status = gr.HTML(
            value=""
        )

    # -------------------------
    # FOOTER
    # -------------------------

    gr.HTML(
        """
        <div style="
            text-align:center;
            padding:30px 10px;
            color:#938793;
            font-size:12px;
            line-height:1.8;
        ">
            <strong>Haneul Studio Pro</strong><br>
            Your Beauty. Your Colours. Your Signature.<br>
            India
        </div>
        """
    )

    # ========================================================
    # 5. CONNECT THE ANALYSE BUTTON
    # ========================================================

    analyse_button.click(
        fn=handle_analysis_and_payment,

        inputs=[
            customer_name_input,
            photo1_input,
            photo2_input,
            photo3_input,
        ],

        outputs=[
            customer_user_id,
            customer_record_state,
            preview_output,
            analysis_status_output,
            payment_instructions_output,
        ]
    )

    # ========================================================
    # 6. CONNECT PAYMENT STATUS REFRESH
    # ========================================================

    payment_status_button.click(
        fn=refresh_customer_payment_status,

        inputs=[
            customer_user_id
        ],

        outputs=[
            payment_status_output
        ]
    )

    # ========================================================
    # 7. CONNECT SECURE PDF DOWNLOAD
    # ========================================================

    download_button.click(
        fn=handle_report_download,

        inputs=[
            customer_user_id
        ],

        outputs=[
            report_download_output,
            report_download_status,
        ]
    )


logger.info(
    "Section 18 loaded: complete Gradio customer interface."
)


# ============================================================
# SECTION 19 — LAUNCH APPLICATION
# ============================================================

if __name__ == "__main__":

    logger.info(
        "Starting Haneul Studio Pro India..."
    )

    demo.launch(
        server_name="0.0.0.0",
        server_port=int(os.getenv("PORT", "7860")),
        show_error=True
    )




