"""
=============================================================
  TASK AUTOMATION WITH PYTHON SCRIPTS
  Three Real-Life Automation Tasks in One File
  Concepts: os, shutil, re, requests, file handling
=============================================================

TASKS:
  1. Move all .jpg files from a folder to a new folder
  2. Extract all email addresses from a .txt file
  3. Scrape the title of a webpage and save it

Run:  python task_automation.py
"""

import os
import re
import shutil
import requests
from html.parser import HTMLParser


# ─────────────────────────────────────────────
# HELPERS
# ─────────────────────────────────────────────

def separator(title: str) -> None:
    print(f"\n{'='*55}")
    print(f"  {title}")
    print(f"{'='*55}")


# ─────────────────────────────────────────────
# TASK 1 — Move .jpg files to a new folder
# ─────────────────────────────────────────────

def move_jpg_files(source_folder: str, destination_folder: str) -> None:
    """
    Scans source_folder for any file ending in .jpg or .jpeg
    and moves each one into destination_folder, creating it
    if it does not exist yet.
    """
    separator("TASK 1: Move .jpg Files")

    # ── Validate source ──────────────────────────────────────
    if not os.path.isdir(source_folder):
        print(f"[ERROR] Source folder not found: {source_folder}")
        return

    # ── Create destination if needed ─────────────────────────
    os.makedirs(destination_folder, exist_ok=True)
    print(f"Source      : {os.path.abspath(source_folder)}")
    print(f"Destination : {os.path.abspath(destination_folder)}")

    # ── Find and move ─────────────────────────────────────────
    moved = 0
    for filename in os.listdir(source_folder):
        if filename.lower().endswith((".jpg", ".jpeg")):
            src_path  = os.path.join(source_folder, filename)
            dest_path = os.path.join(destination_folder, filename)

            # Handle name collisions by appending a counter
            if os.path.exists(dest_path):
                base, ext = os.path.splitext(filename)
                counter   = 1
                while os.path.exists(dest_path):
                    dest_path = os.path.join(
                        destination_folder, f"{base}_{counter}{ext}"
                    )
                    counter += 1

            shutil.move(src_path, dest_path)
            print(f"  Moved → {os.path.basename(dest_path)}")
            moved += 1

    if moved == 0:
        print("  No .jpg / .jpeg files found in source folder.")
    else:
        print(f"\n✔  {moved} file(s) moved successfully.")


# ─────────────────────────────────────────────
# TASK 2 — Extract email addresses from a .txt
# ─────────────────────────────────────────────

def extract_emails(input_file: str, output_file: str) -> None:
    """
    Reads input_file, finds every email address using a
    regular expression, de-duplicates them, and writes the
    sorted list to output_file (one address per line).
    """
    separator("TASK 2: Extract Email Addresses")

    # ── Validate input ────────────────────────────────────────
    if not os.path.isfile(input_file):
        print(f"[ERROR] Input file not found: {input_file}")
        return

    # ── Read text ─────────────────────────────────────────────
    with open(input_file, "r", encoding="utf-8") as f:
        text = f.read()

    print(f"Input file  : {os.path.abspath(input_file)}")
    print(f"Output file : {os.path.abspath(output_file)}")

    # ── Regex pattern ─────────────────────────────────────────
    # Covers most valid RFC-5322 local parts and common TLDs
    pattern = r"[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}"
    emails  = sorted(set(re.findall(pattern, text)))

    # ── Write results ─────────────────────────────────────────
    with open(output_file, "w", encoding="utf-8") as f:
        for email in emails:
            f.write(email + "\n")

    if emails:
        print(f"\n  Found {len(emails)} unique email(s):")
        for e in emails:
            print(f"    • {e}")
        print(f"\n✔  Results saved to {output_file}")
    else:
        print("  No email addresses found in the file.")


# ─────────────────────────────────────────────
# TASK 3 — Scrape a webpage title and save it
# ─────────────────────────────────────────────

class _TitleParser(HTMLParser):
    """Minimal HTML parser that extracts the <title> text."""

    def __init__(self):
        super().__init__()
        self._in_title = False
        self.title     = ""

    def handle_starttag(self, tag, attrs):
        if tag.lower() == "title":
            self._in_title = True

    def handle_endtag(self, tag):
        if tag.lower() == "title":
            self._in_title = False

    def handle_data(self, data):
        if self._in_title:
            self.title += data


def scrape_page_title(url: str, output_file: str) -> None:
    """
    Fetches url, parses the HTML <title> tag using Python's
    built-in html.parser (no third-party libs needed), and
    appends the result to output_file with a timestamp.
    """
    separator("TASK 3: Scrape Webpage Title")

    print(f"URL         : {url}")
    print(f"Output file : {os.path.abspath(output_file)}")

    # ── HTTP request ──────────────────────────────────────────
    headers = {"User-Agent": "Mozilla/5.0 (TaskAutomation/1.0)"}
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
    except requests.exceptions.ConnectionError:
        print("[ERROR] Could not connect. Check your internet connection.")
        return
    except requests.exceptions.Timeout:
        print("[ERROR] Request timed out.")
        return
    except requests.exceptions.HTTPError as e:
        print(f"[ERROR] HTTP error: {e}")
        return

    # ── Parse title ───────────────────────────────────────────
    parser = _TitleParser()
    parser.feed(response.text)
    title = parser.title.strip() or "(no <title> tag found)"

    # ── Save result ───────────────────────────────────────────
    from datetime import datetime
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(output_file, "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}]  {url}\n")
        f.write(f"Title: {title}\n")
        f.write("-" * 55 + "\n")

    print(f"\n  Page title : {title}")
    print(f"✔  Saved to {output_file}")


# ─────────────────────────────────────────────
# DEMO / SELF-TEST  (runs when you execute the file)
# ─────────────────────────────────────────────

def _setup_demo_data() -> None:
    """Creates temporary sample files so the demo works standalone."""

    # Task 1 — create a fake source folder with some .jpg files
    os.makedirs("demo_source", exist_ok=True)
    for name in ["photo1.jpg", "photo2.JPG", "document.pdf", "image.jpeg"]:
        open(os.path.join("demo_source", name), "w").close()
    print("[Setup] Created demo_source/ with sample files.")

    # Task 2 — create a sample text file full of email addresses
    sample_text = """
    Hello team,

    Please reach out to alice@example.com or bob.smith@company.org
    for the report. CC manager@workplace.net and hr@company.org.
    Duplicates like alice@example.com should appear only once.
    Invalid entries like @broken and noatsign.com are ignored.
    """
    with open("demo_emails_input.txt", "w") as f:
        f.write(sample_text)
    print("[Setup] Created demo_emails_input.txt with sample text.")


def main() -> None:
    print("\n" + "="*55)
    print("  PYTHON TASK AUTOMATION — ALL THREE TASKS")
    print("="*55)

    # ── Set up demo data ──────────────────────────────────────
    _setup_demo_data()

    # ── Run Task 1 ────────────────────────────────────────────
    move_jpg_files(
        source_folder      = "demo_source",
        destination_folder = "demo_jpg_output"
    )

    # ── Run Task 2 ────────────────────────────────────────────
    extract_emails(
        input_file  = "demo_emails_input.txt",
        output_file = "demo_emails_output.txt"
    )

    # ── Run Task 3 ────────────────────────────────────────────
    # Replace this URL with any public webpage you want to scrape
    scrape_page_title(
        url         = "https://raw.githubusercontent.com/python/cpython/main/README.rst",
        output_file = "demo_titles_output.txt"
    )

    print("\n" + "="*55)
    print("  ALL TASKS COMPLETE")
    print("="*55 + "\n")


if __name__ == "__main__":
    main()