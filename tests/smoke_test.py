#!/usr/bin/env python3
"""Headless-browser smoke test: serve the site and check the page actually works."""
import json
import socket
import subprocess
import sys
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
N = len(json.loads((ROOT / "papers.json").read_text(encoding="utf-8")))


def free_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def main():
    port = free_port()
    server = subprocess.Popen(
        [sys.executable, "-m", "http.server", str(port), "--bind", "127.0.0.1"],
        cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    base = f"http://127.0.0.1:{port}/"
    failures = []

    def check(name, cond, detail=""):
        print(("PASS " if cond else "FAIL ") + name + (f" ({detail})" if detail and not cond else ""))
        if not cond:
            failures.append(name)

    try:
        for _ in range(50):
            try:
                socket.create_connection(("127.0.0.1", port), timeout=0.2).close()
                break
            except OSError:
                time.sleep(0.1)

        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page()
            errs = []
            page.on("pageerror", lambda e: errs.append(str(e)))
            page.on("console", lambda m: m.type == "error" and errs.append(m.text))

            page.goto(base)
            page.wait_for_selector(".card", timeout=10000)
            check("all papers render", page.locator(".card").count() == N,
                  f"{page.locator('.card').count()} cards, expected {N}")
            check("count text", page.inner_text("#c").startswith(f"{N} of {N} papers"), page.inner_text("#c"))

            first = page.locator(".card a").first.get_attribute("href")
            check("OpenReview links", first.startswith("https://openreview.net/forum?id="), first)

            page.locator(".card .st").first.click()
            page.reload()
            page.wait_for_selector(".card")
            check("stars persist across reload", "1 starred" in page.inner_text("#c"), page.inner_text("#c"))

            page.click("#tiers [data-k='1']")
            page.click("#cats [data-k='C']")
            check("filters write to URL", page.evaluate("location.hash") == "#cat=C&tier=1",
                  page.evaluate("location.hash"))
            filtered = page.locator(".card").count()
            check("filters narrow the list", 0 < filtered < N, str(filtered))

            page.goto(base + "#cat=C&tier=1")
            page.reload()
            page.wait_for_selector(".card")
            check("deep link restores filters", page.locator(".card").count() == filtered)

            page.click("#rs")
            page.fill("#q", "grpo")
            hits = page.locator(".card").count()
            check("search finds results", 0 < hits < N, str(hits))
            page.fill("#q", "zzzz-no-match")
            check("empty state shown", "No papers match" in page.inner_text("#l"))

            check("no console or page errors", not errs, "; ".join(errs))
            browser.close()
    finally:
        server.terminate()

    print(f"{len(failures)} failures")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
