"""Checks that the version in this folder is the one online. Run: python -I _tools/live.py"""
import re, sys, time, urllib.request
from pathlib import Path

HOSTS = ["https://izoproduction.pages.dev/", "https://bouhaddouerrdid-cpu.github.io/zackph-portfolio/"]
local = (Path(__file__).resolve().parent.parent / "index.html").read_text(encoding="utf-8").strip()


def fetch(u):
    r = urllib.request.Request(f"{u}?c={time.time()}", headers={"User-Agent": "Mozilla/5.0"})
    return urllib.request.urlopen(r, timeout=20).read().decode("utf-8").replace("\r\n", "\n").strip()


failed = False
for host in HOSTS:
    why = ""
    for _ in range(16):
        try:
            why = "" if fetch(host) == local else "another version is online"
        except Exception as ex:
            why = str(ex)
        if not why:
            break
        time.sleep(15)
    failed = failed or bool(why)
    print(f"fail: {why}" if why else "pass", host)
sys.exit(1 if failed else 0)
