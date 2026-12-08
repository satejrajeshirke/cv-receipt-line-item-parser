import re
def extract_total(text):
    m = re.search(r"\bTOTAL\s*[:$]?\s*(\d+\.\d{2})", text, re.I)
    return float(m.group(1)) if m else None
