from __future__ import annotations
from pathlib import Path
from typing import Set

from ip_utils import extract_ips_from_text

class TextFileParser:
    def extract_ips(self, path: Path) -> List[str]:
        ips: List[str] = []
        with path.open("r", encoding="utf-8", errors="ignore") as f:
            for line in f:
                for ip in extract_ips_from_text(line):
                    ips.append(ip)
        return ips
