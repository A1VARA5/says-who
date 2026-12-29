#!/usr/bin/env python3
"""Opens every source and looks for the exact quote. Don't trust me, run it.

    python scripts/check.py

Exit 0: every quote is still there. 1: a quote is missing or a file is wrong. 2: a page would not open.
Made by MANIFESTA. https://x.com/MAN1FE5TA   MIT licence.
"""
import html as entities
import os
import re
import sys
import urllib.request

VERDICTS = ("Wrong.", "Half true.", "True.", "Nobody knows.")
PAIR = re.compile(r"((?:^>[^\n]*\n)+)\s*\[[^\]]*\]\((\S+)\), read (\d{4}-\d\d-\d\d)", re.M)


def quotes(text):
    return [(" ".join(l.lstrip("> ").strip() for l in q.strip().splitlines()), url, day) for q, url, day in PAIR.findall(text)]


def problems(text):
    found, bad = quotes(text), []
    if not re.match(r'# "[^\n]+"\n', text):
        bad.append('first line must be # "the claim"')
    if not re.search(r"^\*\*(%s)\*\*" % "|".join(map(re.escape, VERDICTS)), text, re.M):
        bad.append("needs a verdict: " + ", ".join(VERDICTS))
    if not found:
        bad.append("no quote with a link and a date")
    if len(re.findall(r"(?:^>[^\n]*(?:\n|$))+", text, re.M)) != len(found):
        bad.append("a quote has no link and date under it")
    bad += [f"not an https link: {u}" for _, u, _ in found if not u.startswith("https://")]
    return bad


def flat(s):
    s = entities.unescape(s)
    for a, b in (("\u2018", "'"), ("\u2019", "'"), ("\u201c", '"'), ("\u201d", '"'), ("\u2013", "-"), ("\u2014", "-")):
        s = s.replace(a, b)
    return " ".join(s.split()).lower()


def on_page(quote, page, html=True):
    if html:
        page = re.sub(r"(?is)<(script|style)\b.*?</\1\s*>", " ", page)
        page = re.sub(r"(?s)<[^>]+>", "", page)
    return flat(quote) in flat(page)


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (says-who quote check)"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read(8_000_000).decode("utf-8", "replace"), "html" in r.headers.get("Content-Type", "")


def run(folder, fetch=fetch, out=print):
    files = sorted(f for f in os.listdir(folder) if f.endswith(".md"))
    if not files:
        out("no claims found")
        return 2
    wrong = closed = good = 0
    for f in files:
        with open(os.path.join(folder, f), encoding="utf-8") as h:
            text = h.read()
        for p in problems(text):
            wrong += 1
            out(f"FIX      {f}: {p}")
        for quote, url, _ in quotes(text):
            if not url.startswith("https://"):
                continue
            try:
                page, is_html = fetch(url)
            except (OSError, ValueError) as e:
                closed += 1
                out(f"CLOSED   {f}: {url} ({e})")
                continue
            if on_page(quote, page, is_html):
                good += 1
                out(f"THERE    {f}: {quote[:70]}")
            else:
                wrong += 1
                out(f"MISSING  {f}: {quote[:70]}")
    out(f"\n{len(files)} claims. {good} quotes there, {wrong} problems, {closed} pages would not open.")
    return 1 if wrong else 2 if closed else 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(run(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "claims")))
