"""Checks that the version in this folder is the one online. Run: python -I _tools/live.py"""
import sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HOSTS = ["https://izoproduction.pages.dev/", "https://bouhaddouerrdid-cpu.github.io/zackph-portfolio/"]
FILES = ["index.html", "de/index.html", "assets/style.css", "assets/site.js"]


def fetch(u):
    r = urllib.request.Request(f"{u}?c={time.time()}", headers={"User-Agent": "Mozilla/5.0"})
    return urllib.request.urlopen(r, timeout=20).read().decode("utf-8").replace("\r\n", "\n").strip()


def check(job):
    """Waits up to 90 seconds: a deployment takes about one minute."""
    host, name = job
    page = name.removesuffix("index.html")
    local = (ROOT / name).read_text(encoding="utf-8").strip()
    end = time.time() + 90
    while True:
        try:
            why = "" if fetch(host + page) == local else "another version is online"
        except Exception as ex:
            why = str(ex)
        if not why or time.time() > end:
            return host + page, why
        time.sleep(5)


with ThreadPoolExecutor(8) as pool:
    results = list(pool.map(check, [(h, f) for h in HOSTS for f in FILES]))
for address, why in results:
    print(f"fail: {why}" if why else "pass", address)
sys.exit(1 if any(why for _, why in results) else 0)
