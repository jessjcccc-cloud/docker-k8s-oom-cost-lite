#!/usr/bin/env python3
"""MIT Lite: Docker Compose OOM & Exposed DB Port Quick Checker (Pure Python 3 Stdlib)."""
from __future__ import annotations
import argparse, re
from pathlib import Path

DB_PORTS = {"5432", "3306", "6379", "27017", "9200"}

def scan_compose(path: Path) -> list[str]:
    txt = path.read_text(encoding="utf-8")
    issues: list[str] = []
    if ":latest" in txt:
        issues.append("[HIGH] Unpinned :latest image tag detected.")
    if re.search(r"privileged:\s*true", txt, re.I):
        issues.append("[CRITICAL] privileged: true container detected.")
    if "memory:" not in txt and "mem_limit:" not in txt:
        issues.append("[CRITICAL] No memory limit found in compose file.")
    for port in DB_PORTS:
        if f"{port}:{port}" in txt and f"127.0.0.1:{port}" not in txt:
            issues.append(f"[CRITICAL] Database port {port} appears exposed on 0.0.0.0.")
    return issues

def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Lite offline Docker Compose OOM & DB port checker.")
    ap.add_argument("compose_file", help="Path to docker-compose.yml")
    args = ap.parse_args(argv)
    issues = scan_compose(Path(args.compose_file))
    for i in issues:
        print(i)
    print(f"Total Lite findings: {len(issues)}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
