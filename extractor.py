import re
import json

"""
Regex Data Extraction Program
Author: Junior Frontend Developer

SECURITY NOTE:
- Input text is treated as UNTRUSTED
- Malformed or malicious patterns are ignored
- Sensitive data (credit cards) are masked
"""

# -----------------------------
# REGEX PATTERNS
# -----------------------------

# Matches standard email formats like user@example.com
EMAIL_REGEX = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'

# Matches only safe http/https URLs (blocks javascript:)
URL_REGEX = r'https?:\/\/[^\s<>"]+'

# Matches common phone number formats
# Examples: (123) 456-7890, 123.456.7890
PHONE_REGEX = r'(?:\(\d{3}\)|\d{3})[\s.-]?\d{3}[\s.-]?\d{4}'

# Matches 16-digit credit card numbers
# Examples: 1234-5678-9012-3456
CARD_REGEX = r'(?:\d{4}[-\s]?){3}\d{4}'

# Matches 24-hour and 12-hour time formats
# Examples: 14:30, 2:45 PM
TIME_REGEX = r'(?:[01]?\d|2[0-3]):[0-5]\d(?:\s?[APMapm]{2})?'

# Matches basic HTML tags
HTML_REGEX = r'<\/?[a-zA-Z][^>]*>'

# Matches valid hashtags (must start with a letter)
HASHTAG_REGEX = r'\#[a-zA-Z][a-zA-Z0-9_]*'


# -----------------------------
# SECURITY FUNCTIONS
# -----------------------------

def mask_credit_card(card):
    """
    Masks credit card numbers to prevent sensitive data exposure
    """
    digits = re.sub(r'\D', '', card)
    return '**** **** **** ' + digits[-4:]


# -----------------------------
# MAIN PROGRAM
# -----------------------------

# Read raw input text
with open("sample_input.txt", "r") as file:
    raw_text = file.read()

# Extract data using regex
emails = re.findall(EMAIL_REGEX, raw_text)
urls = re.findall(URL_REGEX, raw_text)
phones = re.findall(PHONE_REGEX, raw_text)
raw_cards = re.findall(CARD_REGEX, raw_text)
times = re.findall(TIME_REGEX, raw_text)
raw_html = re.findall(HTML_REGEX, raw_text)
hashtags = re.findall(HASHTAG_REGEX, raw_text)

# Remove unsafe script tags
safe_html = [tag for tag in raw_html if "script" not in tag.lower()]

# Mask sensitive credit card data
cards = [mask_credit_card(card) for card in raw_cards]

# Structured output
output = {
    "emails": emails,
    "urls": urls,
    "phone_numbers": phones,
    "credit_cards": cards,
    "times": times,
    "html_tags": safe_html,
    "hashtags": hashtags
}

# Write output to file
with open("sample_output.json", "w") as out:
    json.dump(output, out, indent=4)

print("Extraction complete. Output saved to sample_output.json")
