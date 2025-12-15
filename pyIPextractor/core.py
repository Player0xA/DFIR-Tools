from __future__ import annotations
from pathlib import Path
from typing import Set
from parsers import TextFileParser

_TEXT_EXTS = {
        ".txt",
    ".log",
    ".csv",
    ".json",
    ".xml",
    ".conf",
    ".ini"
}

class IPExtractor:
    def extract_from_file(self, file_path: str | Path) -> List[str]:
        path = Path(file_path).expanduser().resolve()

        if not path.exists():
            raise FileNotFoundError(f"Archivo no encontrado: {path}")
        if not path.is_file():
            raise ValueError(f"Path is not regular file: {path}")

        ext = path.suffix.lower()

        if ext in _TEXT_EXTS:
            parser = TextFileParser()
        else:
            raise ValueError(f"Unsupported file extension: {ext}")

        return parser.extract_ips(path)
