#!/usr/bin/env python3
"""Parse Europresse result pages copied and pasted into Word (.docx) or text (.txt).

Input : europresse/lists/EQ_nnn*.docx|.txt (pasted result pages; several files per query allowed)
        (QUE1_1.docx and similar names in the project root are also picked up and mapped to EQ_001 etc.)
Output: europresse/result_list.csv   one row per hit: Query_ID, List_File, Rank, Source, Title, Date, Words,
                                     Snippet, Already_Exported (title found in europresse/articles.csv)
        europresse/result_list_report.txt

Each hit on the result page appears as: source line, title line, "YYYY-MM-DD • N mots", snippet line.
"""
import csv
import os
import re
import sys
import unicodedata
import zipfile
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EP = os.path.join(ROOT, "europresse")
LISTS = os.path.join(EP, "lists")
DATE_RE = re.compile(r"^(\d{4}-\d{2}-\d{2})\s*•\s*([\d\s \xa0]+)\s*mots")


def norm(s):
    s = unicodedata.normalize("NFKD", s.lower())
    return re.sub(r"[^a-z0-9]+", " ", "".join(c for c in s if not unicodedata.combining(c))).strip()


def lines_of(path):
    if path.lower().endswith(".docx"):
        x = zipfile.ZipFile(path).read("word/document.xml").decode("utf-8")
        paras = re.findall(r"<w:p[ >].*?</w:p>", x, flags=re.S)
        out = []
        for p in paras:
            t = "".join(re.findall(r"<w:t[^>]*>(.*?)</w:t>", p, flags=re.S))
            t = t.replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">").replace("&quot;", '"').replace("&apos;", "'")
            out.append(t)
        return out
    return open(path, encoding="utf-8", errors="replace").read().splitlines()


def query_id(fname):
    m = re.search(r"(EQ_\d{3}|EP_\d{4})", fname)
    if m:
        return m.group(1)
    m = re.search(r"QUE(\d+)", fname, re.I)
    return f"EQ_{int(m.group(1)):03d}" if m else ""


def parse(path):
    L = [l.strip() for l in lines_of(path)]
    hits = []
    for k, l in enumerate(L):
        m = DATE_RE.match(l)
        if not m:
            continue
        j = k - 1
        while j >= 0 and not L[j]:
            j -= 1
        title = L[j].replace(" [...]", "").strip() if j >= 0 else ""
        j2 = j - 1
        while j2 >= 0 and not L[j2]:
            j2 -= 1
        src = L[j2] if j2 >= 0 else ""
        n = k + 1
        while n < len(L) and not L[n]:
            n += 1
        snip = L[n] if n < len(L) and not DATE_RE.match(L[n]) else ""
        hits.append(dict(Source=src, Title=title, Date=m.group(1), Words=re.sub(r"\D", "", m.group(2)), Snippet=snip))
    return hits


def main():
    os.makedirs(LISTS, exist_ok=True)
    files = [os.path.join(LISTS, f) for f in sorted(os.listdir(LISTS)) if f.lower().endswith((".docx", ".txt"))]
    files += [os.path.join(ROOT, f) for f in sorted(os.listdir(ROOT)) if re.match(r"QUE\d+.*\.(docx|txt)$", f, re.I)]
    if not files:
        sys.exit("No pasted result list found")
    known = set()
    ap = os.path.join(EP, "articles.csv")
    if os.path.exists(ap):
        known = {norm(r["Title"])[:60] for r in csv.DictReader(open(ap, encoding="utf-8"))}
    rows, seen = [], set()
    for f in files:
        q = query_id(os.path.basename(f))
        for i, h in enumerate(parse(f), 1):
            key = (norm(h["Title"])[:60], h["Date"], norm(h["Source"])[:20])
            if key in seen:
                continue
            seen.add(key)
            rows.append(dict(Query_ID=q, List_File=os.path.basename(f), Rank=i, **h,
                             Already_Exported="yes" if norm(h["Title"])[:60] in known else ""))
    cols = ["Query_ID", "List_File", "Rank", "Source", "Title", "Date", "Words", "Snippet", "Already_Exported"]
    with open(os.path.join(EP, "result_list.csv"), "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)
    rep = [f"Files: {len(files)}; hits: {len(rows)}; already exported: {sum(1 for r in rows if r['Already_Exported'])}",
           "By month: " + str(sorted(Counter(r['Date'][:7] for r in rows).items())),
           "By query: " + str(Counter(r['Query_ID'] for r in rows)), "Top sources:"]
    rep += [f"  {n:4d}  {s}" for s, n in Counter(r["Source"] for r in rows).most_common(20)]
    open(os.path.join(EP, "result_list_report.txt"), "w", encoding="utf-8").write("\n".join(rep) + "\n")
    print("\n".join(rep))


if __name__ == "__main__":
    main()
