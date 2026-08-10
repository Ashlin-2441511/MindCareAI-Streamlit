import re


# ==========================================================
# PATIENT ID VALIDATION
# Format: P001, P002, P123
# ==========================================================

def validate_patient_id(patient_id):

    pattern = re.compile(r"^P\d{3}$")

    if not pattern.fullmatch(patient_id):
        raise ValueError(
            "Patient ID must be in the format P001, P002, etc."
        )

    return True


# ==========================================================
# NAME VALIDATION
# ==========================================================

def validate_name(name):

    if not re.fullmatch(r"[A-Za-z ]{2,50}", name):
        raise ValueError(
            "Name should contain only letters and spaces."
        )

    return True


# ==========================================================
# EMAIL VALIDATION
# ==========================================================

def validate_email(email):

    if not re.fullmatch(
        r"^[\w.-]+@[\w.-]+\.\w+$",
        email
    ):
        raise ValueError(
            "Please enter a valid email address."
        )

    return True


# ==========================================================
# PHONE VALIDATION
# ==========================================================

def validate_phone(phone):

    if not re.fullmatch(r"\d{10}", phone):
        raise ValueError(
            "Phone number must contain exactly 10 digits."
        )

    return True


# ==========================================================
# DATE VALIDATION
# Format: DD-MM-YYYY
# ==========================================================

def validate_date(date):

    if not re.fullmatch(
        r"(0[1-9]|[12][0-9]|3[01])-(0[1-9]|1[0-2])-\d{4}",
        date
    ):
        raise ValueError(
            "Date must be in DD-MM-YYYY format."
        )

    return True