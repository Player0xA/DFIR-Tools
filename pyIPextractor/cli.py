from __future__ import annotations
import argparse
from typing import Iterable, List
import sys
from core import IPExtractor

def parse_args(argv: Iterable[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
            description="Extrae direcciones IPv4 de archivos de texto"
        )
    parser.add_argument("file", help="Ruta del archivo")
    parser.add_argument(
            "--sort",
            action="store_true",
            help="Sort unique IPs before printing",
    )
    return parser.parse_args(list(argv) if argv is not None else None)

def main(argv: Iterable[str] | None = None) -> None:
    args = parse_args(argv)
    extractor = IPExtractor()

    try:
        ips = extractor.extract_from_file(args.file)
    except (FileNotFoundError, ValueError, PermissionError) as e:
        print(f"Error: {e}", file=sys.stderr)
        raise SystemExit(1)

    if args.sort:
        ip_list: List[str] = sorted(set(ips), key=str)
    else:
        ip_list = ips


    for ip in ip_list:
        print(ip)

if __name__ == "__main__":
    main()
