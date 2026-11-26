"""Judgments on LIPJ (Privy Council 143, Court of Appeal 144, Supreme Court 145) into a case-law repo.
One file and one commit per decision, dated noon America/Jamaica on the day of judgment found in the text.
Protected matters (children, family, adoption, sexual offences, anonymised parties) are left out."""
import json, os, re, subprocess, sys, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build

COURT = {143: ("privy-council", "Judicial Committee of the Privy Council"), 144: ("court-of-appeal", "Court of Appeal of Jamaica"),
         145: ("supreme-court", "Supreme Court of Judicature of Jamaica")}
PROTECTED = re.compile(r"(?i)\b(child|children|minor|juvenile|adoption|custody|guardian|divorce|matrimonial|family|maintenance|"
                       r"sexual|rape|incest|carnal|buggery|mental health|in camera)\b|\b[A-Z]\.\s?[A-Z]\.?(\s|$)|\b[A-Z]{1,2}\s+v\b")
DATE = re.compile(r"(?i)(\d{1,2})\s*(?:st|nd|rd|th)?\s+(?:day\s+of\s+)?(january|february|march|april|may|june|july|august|september|"
                  r"october|november|december),?\s+((?:19|20)\d\d)")


def judgment_day(text):
    head = text[:4000]
    m = re.search(r"(?i)(?:judgment\s+(?:delivered|given)|delivered|date\s+of\s+judgment)[^\n]{0,40}\n?[^\n]{0,60}", head)
    cands = []
    if m:
        cands = list(DATE.finditer(head[m.start():m.start() + 200]))
    if not cands:
        cands = list(DATE.finditer(head))
    if not cands:
        return None
    ds = []
    for c in cands:
        try:
            ds.append(datetime.date(int(c.group(3)), build.MONTHS[c.group(2).lower()], int(c.group(1))))
        except ValueError:
            pass
    return max(ds) if ds else None


def main():
    repo = sys.argv[1]
    rows, held = [], []
    for fn in os.listdir(build.CACHE):
        d = json.load(open(os.path.join(build.CACHE, fn), encoding="utf-8"))
        cat = d.get("_category")
        if cat not in COURT or "data" not in d:
            continue
        a = d["data"]["attributes"]
        title = re.sub(r"\s+", " ", (a.get("shortTitle") or "").strip())
        if re.match(r"(?i)^test\b", title):
            continue
        parts = re.split(r"(?i)\s+v\.?\s+", title)
        same = len(parts) == 2 and (re.match(r"[A-Za-z'-]+", parts[0]) or [None])[0] and             re.match(r"[A-Za-z'-]+", parts[1]) and re.match(r"[A-Za-z'-]+", parts[0])[0].lower() in parts[1].lower().split(" (")[0] and             re.match(r"(?i)(r|regina|the|attorney|ag)", parts[1]) is None
        same = same or re.search(r"(?i)\b([A-Za-z'-]{3,})\b[^\n]{0,40}?\bv\.?\s+\1\b", title)
        if PROTECTED.search(title) or same:
            held.append((cat, d["data"]["id"], title, "protected matter (title names a child, family or sexual-offence matter, or anonymised parties)"))
            continue
        pgs = build.pages(a)
        if not any((p.get("text") or "").strip() for p in pgs):
            held.append((cat, d["data"]["id"], title, "no text: image-only, not OCRed here"))
            continue
        text = build.clean_text(pgs)
        day = judgment_day(text)
        if not day or day > build.TODAY:
            held.append((cat, d["data"]["id"], title, "no judgment day found in the text"))
            continue
        sf = ((a.get("sourceFile") or {}).get("data") or {}).get("attributes") or {}
        rows.append((day, cat, d["data"]["id"], title, text, sf.get("url"), len(pgs)))
    rows.sort()
    p = subprocess.Popen(["git", "-C", repo, "fast-import", "--quiet", "--done"], stdin=subprocess.PIPE)
    w = p.stdin
    def data(b):
        w.write(f"data {len(b)}\n".encode()); w.write(b); w.write(b"\n")
    used = set()
    for seq, (day, cat, rid, title, text, url, n) in enumerate(rows):
        folder, court = COURT[cat]
        path = f"{folder}/{day.year}/{day.isoformat()}-{build.slug(title)[:70]}.md"
        if path in used:
            path = path[:-3] + f"-{rid}.md"
        used.add(path)
        msg = (f"{title}: {court}, judgment of {day.isoformat()}\n\n"
               f"{title}, {court}, as the Legal Information Portal of Jamaica publishes it ({n} pages). The text is the\n"
               f"portal's machine-read text of its scan or PDF, as served.\n\n"
               f"Kind: judgment\nCourt: {court}\nDecided: {day.isoformat()}\nIn-force: {day.isoformat()}\n"
               f"In-force-basis: day of judgment as printed in the text\nText-source: LIPJ machine-read text\nLipj-record: {rid}\n"
               f"Source: https://lipj.gov.jm/record/{rid}\n" + (f"Source-pdf: https://lipj.gov.jm/cms{url}\n" if url else ""))
        when = build.git_when(day, seq)
        w.write(b"commit refs/heads/main\n")
        w.write(f"author {court} <{folder}@lipj.gov.jm.invalid> {when}\ncommitter Lexifina <jamaica-law@lexifina.com> {when}\n".encode())
        data(msg.encode("utf-8"))
        w.write(f"M 100644 inline {path}\n".encode()); data(text.encode("utf-8"))
        w.write(b"\n")
    w.write(b"done\n"); w.close(); p.wait()
    json.dump(held, open(os.path.join(build.ROOT, "held-caselaw.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"committed {len(rows)} decisions; held {len(held)}; rc {p.returncode}")


main()
