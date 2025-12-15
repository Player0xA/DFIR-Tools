
from __future__ import annotations
import re
from typing import List

_IPV4_REGEX = re.compile(
        r"\b("
    r"(?:25[0-5]|2[0-4]\d|1?\d?\d)\."
    r"(?:25[0-5]|2[0-4]\d|1?\d?\d)\."
    r"(?:25[0-5]|2[0-4]\d|1?\d?\d)\."
    r"(?:25[0-5]|2[0-4]\d|1?\d?\d)"
    r")\b"
)

def extract_ips_from_text(text:str) -> List[str]:
    """
    Extract all IPv4 addresses from a text block.
    Returns a list (may contain duplicates).
    """
    return _IPV4_REGEX.findall(text)
