#!/usr/bin/env python3
"""Parse Europresse PDF exports ("Documents sauvegardés") into an article table.

Input : europresse/exports/EP_nnnn*.pdf (Query_ID taken from the file name)
Output: europresse/articles.csv     one row per unique Europresse document
        europresse/articles_text/   one .txt per document (full text or teaser)
        europresse/parse_report.txt counts by export, source, coverage and access

Article boundaries come from the PDF outline (level-2 entries "Source • Title", with start page).
Metadata come from the first page of each article: document ID (news·YYYYMMDD·CODE·id or web·...),
source type, periodicity, geographic coverage, provenance, word count. Body text is taken from spans in
the body font range, excluding page headers, footers and the metadata column.
Web references hosted outside Europresse carry only a teaser and a link: Access is set to "Teaser".
Duplicates: same document ID across exports are merged (Query_IDs joined); syndicated copies
(MSN, Yahoo) with the same normalized title as another document are flagged in Duplicate_Of.
Requires PyMuPDF (pip install pymupdf).
"""
import csv
import os
import re
import sys
import unicodedata
from collections import Counter, OrderedDict

try:
    import pymupdf as fitz
except ImportError:
    import fitz

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXP = os.path.join(ROOT, "europresse", "exports")
OUT = os.path.join(ROOT, "europresse")
TXT = os.path.join(OUT, "articles_text")
ID_RE = re.compile(r"^(news|web)·(\d{8})·([A-Z0-9]+)·(\S+)$")
AGGREGATORS = ("MSN", "Yahoo", "Boursorama", "Web sites -")
HEADER_Y, FOOTER_Y = 35, 740
LABELS = ("Nom de la source", "Type de source", "Périodicité", "Couverture géographique", "Provenance")


def norm(s):
    s = unicodedata.normalize("NFKD", s.lower())
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


def spans(page):
    out = []
    for b in page.get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            txt = "".join(s["text"] for s in l["spans"])
            if not txt.strip():
                continue
            s0 = max(l["spans"], key=lambda s: len(s["text"].strip()))
            out.append(dict(text=txt, size=s0["size"], bold=bool(s0["flags"] & 16), x=l["bbox"][0], y=l["bbox"][1]))
    return out


def metadata(first_spans):
    meta = {}
    lines = [s for s in first_spans if s["y"] < 260]
    # metadata column: label followed by its value lines until the next label
    col = sorted([s for s in lines if 200 <= s["x"] < 330], key=lambda s: s["y"])
    cur = None
    for s in col:
        t = s["text"].strip()
        if t in LABELS:
            cur = t
            meta[cur] = ""
        elif cur:
            meta[cur] = (meta[cur] + " " + t).strip()
    for s in first_spans:
        m = ID_RE.match(s["text"].strip())
        if m:
            meta["Doc_ID"] = s["text"].strip()
            meta["kind"], meta["ymd"], meta["code"] = m.group(1), m.group(2), m.group(3)
            break
    right = " ".join(s["text"].strip() for s in sorted(lines, key=lambda s: s["y"]) if s["x"] >= 330 and s["y"] < 140)
    w = re.search(r"([\d\s]+)\s*mots", right)
    meta["Words"] = re.sub(r"\s", "", w.group(1)) if w else ""
    meta["Date_Line"] = right
    return meta


def body(doc, p0, p1, first_meta_bottom):
    parts, url = [], ""
    for pno in range(p0, p1 + 1):
        for s in spans(doc[pno]):
            if s["y"] < HEADER_Y or s["y"] > FOOTER_Y:
                continue
            if pno == p0 and s["y"] < first_meta_bottom:
                continue
            t = s["text"]
            if s["size"] < 8.5 and t.strip().startswith("https://"):
                url += t.strip()
                continue
            if 8.0 <= s["size"] <= 13.5 or s["size"] > 13.5:
                parts.append(t)
    text = "\n".join(parts)
    text = re.sub(r"-\n(?=[a-zàâçéèêëîïôûùüÿœ])", "", text)
    text = re.sub(r"(?<![.!?:»\"])\n(?=[a-zàâçéèêëîïôûùüÿœ])", " ", text)
    for junk in ("Lire la suite", "Ce document référence un lien URL de", "site non hébergé par CEDROM-SNi.",
                 "Le présent document est protégé par les lois", "et conventions internationales sur le droit",
                 "d'auteur et son utilisation est régie par ces", "lois et conventions."):
        text = text.replace(junk, "")
    return re.sub(r"\n{2,}", "\n", text).strip(), url


def parse_pdf(path):
    qid = re.match(r"(EP_\d{4})", os.path.basename(path))
    qid = qid.group(1) if qid else ""
    doc = fitz.open(path)
    toc = [t for t in doc.get_toc() if t[0] == 2]
    rows = []
    for i, (_, title, page) in enumerate(toc):
        p0 = page - 1
        p1 = (toc[i + 1][2] - 2) if i + 1 < len(toc) else doc.page_count - 1
        src_title = title.split(" • ", 1)
        src, ttl = (src_title[0], src_title[1]) if len(src_title) == 2 else ("", title)
        sp = spans(doc[p0])
        meta = metadata(sp)
        meta_bottom = max([s["y"] for s in sp if s["x"] >= 200 and s["y"] < 260 and s["size"] <= 8.5] + [0]) + 5
        meta_bottom = max(meta_bottom, max([s["y"] for s in sp if ID_RE.match(s["text"].strip())] + [0]) + 5)
        text, url = body(doc, p0, p1, meta_bottom)
        teaser = "non hébergé par CEDROM" in " ".join(s["text"] for s in spans(doc[p0]) + (spans(doc[p0 + 1]) if p0 + 1 <= p1 else []))
        ymd = meta.get("ymd", "")
        rows.append(OrderedDict(
            Doc_ID=meta.get("Doc_ID", ""), Query_IDs=qid, Export_Files=os.path.basename(path), Source=src.strip(),
            Source_Type=meta.get("Type de source", ""), Periodicity=meta.get("Périodicité", ""),
            Coverage=meta.get("Couverture géographique", ""), Provenance=meta.get("Provenance", ""),
            Date=f"{ymd[:4]}-{ymd[4:6]}-{ymd[6:]}" if ymd else "", Title=ttl.replace("\xa0", " ").strip(),
            Words=meta.get("Words", ""), Access="Teaser" if teaser else "Full text", URL=url, Duplicate_Of="",
            Text_File="", Text_Chars=len(text), _text=text))
    return rows


def main():
    os.makedirs(TXT, exist_ok=True)
    files = sorted(f for f in os.listdir(EXP) if f.lower().endswith(".pdf"))
    if not files:
        sys.exit("No PDF in europresse/exports")
    merged, per_file = OrderedDict(), Counter()
    for f in files:
        for r in parse_pdf(os.path.join(EXP, f)):
            per_file[f] += 1
            key = r["Doc_ID"] or (r["Source"] + "|" + r["Title"])
            if key in merged:
                m = merged[key]
                for fld in ("Query_IDs", "Export_Files"):
                    if r[fld] not in m[fld].split(";"):
                        m[fld] += ";" + r[fld]
            else:
                merged[key] = r
    rows = list(merged.values())
    # syndicated copies: same normalized title as a non-aggregator document
    by_title = {}
    for r in rows:
        if not r["Source"].startswith(AGGREGATORS):
            by_title.setdefault(norm(r["Title"]), r["Doc_ID"])
    for r in rows:
        if r["Source"].startswith(AGGREGATORS):
            orig = by_title.get(norm(r["Title"]))
            if orig and orig != r["Doc_ID"]:
                r["Duplicate_Of"] = orig
    for r in rows:
        fn = re.sub(r"[^A-Za-z0-9_]+", "_", r["Doc_ID"] or r["Title"])[:120] + ".txt"
        with open(os.path.join(TXT, fn), "w", encoding="utf-8") as fh:
            fh.write(f"{r['Source']} | {r['Date']} | {r['Coverage']} | {r['Access']}\n{r['Title']}\n{r['URL']}\n\n{r['_text']}\n")
        r["Text_File"] = os.path.join("articles_text", fn)
    cols = [c for c in rows[0] if not c.startswith("_")]
    with open(os.path.join(OUT, "articles.csv"), "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    rep = [f"Exports: {len(files)}; documents read: {sum(per_file.values())}; unique: {len(rows)}"]
    rep += [f"  {f}: {n}" for f, n in per_file.items()]
    rep.append("Access: " + str(Counter(r["Access"] for r in rows)))
    rep.append("Coverage: " + str(Counter(r["Coverage"] for r in rows)))
    rep.append("Syndicated duplicates flagged: " + str(sum(1 for r in rows if r["Duplicate_Of"])))
    rep.append("Sources:")
    rep += [f"  {n:3d}  {s}" for s, n in Counter(r["Source"] for r in rows).most_common()]
    open(os.path.join(OUT, "parse_report.txt"), "w", encoding="utf-8").write("\n".join(rep) + "\n")
    print("\n".join(rep))


if __name__ == "__main__":
    main()
