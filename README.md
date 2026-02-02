egex Data Extraction Project

This project demonstrates **regex-based data extraction** in Python from raw, untrusted text input.

## Features

- Extracts: emails, URLs, Rwandan phone numbers, credit cards, times, HTML tags, hashtags
- Ignores malformed or hostile input (e.g., javascript URLs, <script> tags)
- Masks sensitive data (credit cards)
- Outputs structured JSON

## Security Considerations

- Input is treated as untrusted
- Malformed or hostile patterns are ignored
- Sensitive data (credit cards) are masked
- Only valid Rwandan phone numbers are accepted

## Files

- `extractor.py` → Python program with regex extraction
- `sample_input.txt` → Example raw input data
- `sample_output.json` → Output after extraction
