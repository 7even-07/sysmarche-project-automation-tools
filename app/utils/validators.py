import re

def validate_mobile_no(phone: str):
    if not phone:
        raise ValueError("Mobile number is required.")

    if not phone.isdigit():
        raise ValueError("Mobile number must contain only digits.")

    if len(phone) != 10:
        raise ValueError("Mobile number must be exactly 10 digits long.")

    if phone[0] not in "6789":
        raise ValueError("Mobile number must start with 6, 7, 8, or 9.")

    return phone

def validate_whatsappp_no(phone: str):
    if not phone:
        return phone  # optional field

    if not phone.isdigit():
        raise ValueError("WhatsApp number must contain only digits.")

    if len(phone) != 10:
        raise ValueError("WhatsApp number must be exactly 10 digits long.")

    if phone[0] not in "6789":
        raise ValueError("WhatsApp number must start with 6, 7, 8, or 9.")

    return phone

def validate_email_addr(email: str):
    if "@" not in email:
        raise ValueError("Email must contain '@' symbol.")

    if email.count("@") != 1:
        raise ValueError("Email must contain only one '@' symbol.")

    local, domain = email.split("@")

    if not local:
        raise ValueError("Email username cannot be empty.")

    if "." not in domain:
        raise ValueError("Email domain must contain a dot (e.g., .com, .in).")

    if domain.startswith(".") or domain.endswith("."):
        raise ValueError("Email domain cannot start or end with a dot.")

    # final regex — light validation
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    if not re.match(pattern, email):
        raise ValueError("Email format is invalid. Example: name@example.com")

    return email
