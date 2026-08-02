"""Export report/index.html to a print-quality PDF via Chrome headless."""

from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HTML = ROOT / "report" / "index.html"
PDF = ROOT / "report" / "MarketPulse_AI_Business_Opportunity_Report.pdf"


def find_chrome() -> str:
    candidates = [
        shutil.which("chrome"),
        shutil.which("google-chrome"),
        shutil.which("chromium"),
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        r"C:\Users\HUAWEI\AppData\Local\Google\Chrome\Application\chrome.exe",
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/usr/bin/google-chrome",
    ]
    for c in candidates:
        if c and Path(c).exists():
            return c
    raise FileNotFoundError("Chrome/Chromium not found; install Chrome to export PDF")


def main() -> None:
    if not HTML.exists():
        print("Missing report/index.html — run: python -m model.build_report", file=sys.stderr)
        sys.exit(1)

    chrome = find_chrome()
    HTML.resolve().as_uri()
    # file:// URL
    url = HTML.resolve().as_uri()
    PDF.parent.mkdir(parents=True, exist_ok=True)

    cmd = [
        chrome,
        "--headless=new",
        "--disable-gpu",
        "--allow-file-access-from-files",
        "--no-pdf-header-footer",
        f"--print-to-pdf={PDF}",
        url,
    ]
    print("Running:", " ".join(cmd))
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        print(proc.stdout)
        print(proc.stderr, file=sys.stderr)
        sys.exit(proc.returncode)
    if not PDF.exists():
        print("PDF was not created", file=sys.stderr)
        sys.exit(1)
    print(f"OK → {PDF} ({PDF.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
