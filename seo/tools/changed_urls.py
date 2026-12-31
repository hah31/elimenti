#!/usr/bin/env python3
"""Which pages changed since they were last sent to Brave or Google?

Reads the indexable URLs from sitemap.xml, finds each page's last
*meaningful* change in git (its <main>, <title> or meta description,
not a nav, footer or button-band rebuild), and compares that date with
the newest row for the URL in seo/ledger.csv.

    python3 seo/tools/changed_urls.py            # pages that need Brave
    python3 seo/tools/changed_urls.py --all      # every page, both engines
    python3 seo/tools/changed_urls.py --since 2026-12-04
    python3 seo/tools/changed_urls.py --min-words 0   # count every edit

"words" is how many words of the page's main text, title and description
differ from the version live at its last Brave submission (or at --since).
Pages under --min-words (default 40) aren't flagged: a one-line edit isn't
worth a resubmission. Use your judgment on anything near the line.

Pages whose last meaningful change is older than --since (default: the
first date in the ledger) are not flagged: the ledger has no record of
them either way.

After submitting, add one row per URL to seo/ledger.csv:
    date,url,engine,result,note
    2026-12-20,https://elimenti.com/faq/,brave,submitted,
engine is brave or google; result is submitted, requested or
already-indexed. Bing needs no rows: the IndexNow workflow covers it.
"""
import argparse
import csv
import difflib
import hashlib
import html as htmllib
import re
import os
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE = "https://elimenti.com"


# Commits are stamped in UTC, but the ledger uses Hashim's date (Chicago).
os.environ["TZ"] = "America/Chicago"


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True,
                          text=True).stdout


def signature(html):
    if not html:
        return None
    parts = []
    for pat in (r"<main\b.*?</main>", r"<title>.*?</title>",
                r'<meta\s+name="description"[^>]*>'):
        m = re.search(pat, html, re.S | re.I)
        parts.append(re.sub(r"\s+", " ", m.group(0)) if m else "")
    return hashlib.sha1("\n".join(parts).encode()).hexdigest()


def words(html):
    if not html:
        return []
    parts = []
    for pat in (r"<main\b.*?</main>", r"<title>.*?</title>",
                r'<meta\s+name="description"[^>]*>'):
        m = re.search(pat, html, re.S | re.I)
        if m:
            parts.append(m.group(0))
    text = " ".join(parts)
    text = re.sub(r'<meta\s+name="description"\s+content="([^"]*)"[^>]*>', r" \1 ", text)
    text = re.sub(r"<script\b.*?</script>", " ", text, flags=re.S | re.I)
    text = htmllib.unescape(re.sub(r"<[^>]+>", " ", text))
    return text.split()


def words_changed(rel, since_date):
    ref = git("rev-list", "-1", f"--before={since_date} 23:59:59", "HEAD").strip()
    old = words(git("show", f"{ref}:{rel}")) if ref else []
    new = words((ROOT / rel).read_text())
    sm = difflib.SequenceMatcher(None, old, new, autojunk=False)
    return sum(max(i2 - i1, j2 - j1) for tag, i1, i2, j1, j2 in sm.get_opcodes()
               if tag != "equal")


def path_for(url):
    rel = url[len(BASE):].lstrip("/")
    if rel == "" or rel.endswith("/"):
        rel += "index.html"
    return rel


def last_meaningful_change(rel):
    log = git("log", "--date=short-local", "--format=%H %cd", "--", rel).split("\n")
    commits = [line.split() for line in log if line.strip()]
    for sha, date in commits:
        new = signature(git("show", f"{sha}:{rel}"))
        old = signature(git("show", f"{sha}^:{rel}"))
        if new != old:
            return date
    return commits[-1][1] if commits else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--since", help="ignore changes before this date")
    ap.add_argument("--min-words", type=int, default=40,
                    help="smallest change worth resubmitting (default 40)")
    ap.add_argument("--all", action="store_true",
                    help="list every page, not only those Brave needs")
    args = ap.parse_args()

    if git("rev-parse", "--is-shallow-repository").strip() == "true":
        oldest = git("log", "--reverse", "--date=short-local", "--format=%cd").split("\n")[0]
        if oldest > "2026-12-01":
            raise SystemExit(
                f"This clone is shallow (history starts {oldest}), so every page would look "
                "changed. Run: git fetch --depth=400 origin main")

    urls = re.findall(r"<loc>(.*?)</loc>", (ROOT / "sitemap.xml").read_text())
    ledger = {}
    first = None
    with open(ROOT / "seo/ledger.csv", newline="") as f:
        for row in csv.DictReader(f):
            first = min(first or row["date"], row["date"])
            key = (row["url"], row["engine"])
            ledger[key] = max(ledger.get(key, ""), row["date"])
    since = args.since or first or "0000-00-00"

    rows = []
    for url in urls:
        rel = path_for(url)
        if not (ROOT / rel).exists():
            continue
        changed = last_meaningful_change(rel) or ""
        brave = ledger.get((url, "brave"), "")
        google = ledger.get((url, "google"), "")
        recent = changed >= since
        n = words_changed(rel, max(brave, since)) if recent and changed > brave else 0
        need_brave = recent and changed > brave and n >= args.min_words
        need_google = recent and changed > google and n >= args.min_words
        if args.all or need_brave:
            rows.append((changed, url, brave or "-", google or "-", n,
                         "yes" if need_brave else "", "maybe" if need_google else ""))

    rows.sort(reverse=True)
    print(f"Changes counted from {since}. Google is optional: request it only "
          "where URL Inspection shows a crawl older than the change.")
    print(f"{'changed':10}  {'last brave':10}  {'last google':11}  {'words':>5}  brave  google  url")
    for changed, url, brave, google, n, nb, ng in rows:
        print(f"{changed:10}  {brave:10}  {google:11}  {n:>5}  {nb:5}  {ng:6}  {url}")
    print(f"\n{sum(1 for r in rows if r[5])} page(s) need Brave "
          f"(changes of {args.min_words}+ words).")


if __name__ == "__main__":
    main()
