
# ==========================================
# HANEUL STUDIO PRO — INDIA CONFIGURATION
# ==========================================

import urllib.parse

# India Google Sheet
INDIA_SPREADSHEET_ID = "1fkdLex1_gzpVf6rdvvLsOI20PbufF36xqGzVIQSknt0"
INDIA_SHEET_NAME = "Form Responses"

# India Google Drive folder
INDIA_DRIVE_FOLDER_ID = "1IXAaaGsyh761vf02ewsV82ClxJDrCzxy"

# India Google Form
INDIA_PAYMENT_FORM_URL = (
    "https://docs.google.com/forms/d/e/"
    "1FAIpQLScSDSQvxZDpQ8its1bH8dIHyo7cZhRzWVa6x3yiJM7rqeaD6g/viewform"
)

# Prefilled Google Form entry IDs
# Based on your example: Test 1 = name, TEST-123 = User ID
INDIA_FORM_NAME_ENTRY_ID = "1872075759"
INDIA_FORM_USER_ID_ENTRY_ID = "42819703"


def create_india_payment_form_url(customer_name, user_id):
    """Create a payment form link prefilled with customer details."""

    params = {
        f"entry.{INDIA_FORM_NAME_ENTRY_ID}": customer_name,
        f"entry.{INDIA_FORM_USER_ID_ENTRY_ID}": user_id,
    }

    return INDIA_PAYMENT_FORM_URL + "?" + urllib.parse.urlencode(params)

