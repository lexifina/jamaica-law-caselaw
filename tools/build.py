"""Build Jamaica's law text from the LIPJ cache into git fast-import commits appended to main.

python -I tools/build.py <repo> [--categories 129,131,141,130]
Each record is one folder, one file per section; one commit per record, dated noon America/Jamaica on its day.
Records already committed (Lipj-record trailer in the history) are skipped, so the build is re-runnable."""
import json, os, re, subprocess, sys, datetime, unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "cache", "records")
SITE = "https://lipj.gov.jm"
MONTHS = {m: i for i, m in enumerate(["january", "february", "march", "april", "may", "june", "july", "august",
                                      "september", "october", "november", "december"], 1)}
FOLDER = {129: "acts", 141: "acts-of-parliament", 131: "subsidiary", 130: "acts-of-parliament"}
HELD = []
TODAY = datetime.date(2026, 11, 26)


def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"^the\s+", "", s.strip())
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s[:90].strip("-") or "untitled"


def pages(a):
    o = a.get("ocr")
    o = o.get("data") if isinstance(o, dict) else o
    o = [x.get("attributes", x) for x in (o or [])]
    return sorted(o, key=lambda x: int(re.sub(r"\D", "", str(x.get("pageNumber") or 0)) or 0))


FURNITURE = re.compile(r"^\s*[\[|(]?\s*The inclusion of this page is authori[sz]ed by.*$", re.I)


def clean_text(pgs):
    out = []
    for p in pgs:
        lines = (p.get("text") or "").replace("\r", "").split("\n")
        # running header: an upper-case first line, and a bare page number line among the first three
        if lines and lines[0].strip() and lines[0].strip().upper() == lines[0].strip() and len(lines[0]) < 90:
            lines = lines[1:]
        for k in range(min(2, len(lines))):
            if re.fullmatch(r"\s*\d{1,4}\s*", lines[k] or ""):
                lines[k] = None
        for ln in lines:
            if ln is None or FURNITURE.match(ln):
                continue
            out.append(ln.rstrip())
    return "\n".join(out).strip() + "\n"


SEC = re.compile(r"^(\d{1,3}[A-Z]{0,3})\s*\.\s*(?:[-—–]+\s*)?(?=\S)", re.M)
SCHED = re.compile(r"^\s*((?:FIRST|SECOND|THIRD|FOURTH|FIFTH|SIXTH|SEVENTH|EIGHTH|NINTH|TENTH)\s+)?SCHEDULE\b.*$", re.M)


def numkey(n):
    m = re.match(r"(\d+)([A-Z]*)", n)
    return (int(m.group(1)), m.group(2))


def split_sections(text):
    ms = list(SEC.finditer(text))
    starts = [i for i, m in enumerate(ms) if m.group(1) == "1"]
    if not starts:
        return None
    # body = the last place the numbering restarts at 1 (the arrangement of sections comes first)
    best = None
    for s in starts:
        seq, last = [ms[s]], numkey("1")
        for m in ms[s + 1:]:
            k = numkey(m.group(1))
            if k > last and k[0] <= last[0] + 3:
                seq.append(m); last = k
        if best is None or len(seq) >= len(best[1]):
            best = ((s,), seq)
    seq = best[1]
    if len(seq) < 2:
        return None
    files = []
    head = text[:seq[0].start()].strip()
    if head:
        files.append(("title.md", head))
    end_body = len(text)
    sm = [m for m in SCHED.finditer(text) if m.start() > seq[-1].start()]
    if sm:
        end_body = sm[0].start()
    seen = set()
    for i, m in enumerate(seq):
        e = seq[i + 1].start() if i + 1 < len(seq) else end_body
        n = m.group(1)
        name = f"section-{int(re.match(r'\d+', n).group()):03d}{re.sub(r'^\d+', '', n).lower()}.md"
        if name in seen:
            return None
        seen.add(name)
        files.append((name, text[m.start():e].strip()))
    for j, s in enumerate(sm):
        e = sm[j + 1].start() if j + 1 < len(sm) else len(text)
        files.append((f"schedule-{j + 1:02d}.md", text[s.start():e].strip()))
    return files


def date_from_text(t):
    m = re.search(r"\[\s*(\d{1,2})\s*(?:st|nd|rd|th)?\.?\s+([A-Za-z]+),?\s+(\d{4})\s*\.?\s*\]", t[:6000])
    if m and m.group(2).lower() in MONTHS:
        try:
            return datetime.date(int(m.group(3)), MONTHS[m.group(2).lower()], int(m.group(1)))
        except ValueError:
            return None
    return None


def act_number(title, fname):
    s = f"{fname} {title}"
    m = re.search(r"(?i)(?:No[._\s]*)?(\d{1,3})[_\s]+of[_\s]+((?:19|20)\d\d)", s)
    if m:
        return int(m.group(1)), int(m.group(2))
    m = re.search(r"(?i)(?<![a-z])No[._\s]*(\d{1,3})(?!\d)", s)
    ys = re.findall(r"(?<!\d)((?:18|19|20)\d\d)(?!\d)", fname) or re.findall(r"(?<!\d)((?:18|19|20)\d\d)(?!\d)", title)
    if m and ys:
        return int(m.group(1)), int(ys[-1])
    return None


def assent_from_text(t):
    m = re.search(r"(?i)assent.{0,200}?(\d{1,2})\s*(?:st|nd|rd|th)?\s*(?:day\s+)?(?:of\s+)?([A-Za-z]+)\.?,?\s+(\d{4})", t[:1500], re.S)
    if m and m.group(2).lower() in MONTHS:
        try:
            return datetime.date(int(m.group(3)), MONTHS[m.group(2).lower()], int(m.group(1)))
        except ValueError:
            return None
    return None


def iso(d):
    return d.isoformat()


def git_when(d, seq):
    # noon America/Jamaica (UTC-05:00, no DST); dates before 1970 are stored from 1970-01-01, a second apart
    t = int(datetime.datetime(d.year, d.month, d.day, 17, 0, tzinfo=datetime.timezone.utc).timestamp())
    if t < 0:
        t = 17 * 3600 + seq
    return f"{t} -0500"


def plan(categories):
    items = []
    for fn in os.listdir(CACHE):
        if not fn.endswith(".json"):
            continue
        d = json.load(open(os.path.join(CACHE, fn), encoding="utf-8"))
        cat = d.get("_category")
        if cat not in categories or "data" not in d:
            continue
        rid = d["data"]["id"]
        a = d["data"]["attributes"]
        title = (a.get("shortTitle") or "").strip()
        if re.match(r"(?i)^test\b", title):
            continue
        doc = ((a.get("document") or {}).get("data") or {}).get("attributes") or {}
        sf = ((a.get("sourceFile") or {}).get("data") or {}).get("attributes") or {}
        pgs = pages(a)
        url = SITE + "/cms" + sf["url"] if sf.get("url") else None
        if not pgs or not any((p.get("text") or "").strip() for p in pgs):
            HELD.append((cat, rid, title, "no text: the portal serves only the page images (image-only PDF; not OCRed here)"))
            continue
        text = clean_text(pgs)
        pagetexts = [clean_text([p]) for p in pgs]
        items.append(dict(cat=cat, id=rid, title=title, doc=doc, url=url, fname=sf.get("name") or "", text=text,
                          npages=len(pgs), pagetexts=pagetexts, published=a.get("publishedAt")))
    return items


def dating(it):
    doc = it["doc"]
    if it["cat"] in (129, 131):
        la = doc.get("lastAmendment")
        if la:
            return datetime.date.fromisoformat(la[:10]), \
                f"last amendment day LIPJ records for this revised text (document.lastAmendment {la[:10]})"
        op = doc.get("operationalDate")
        ed = doc.get("editionYear")
        if ed:
            return datetime.date.fromisoformat(ed[:10]), f"edition of the Revised Laws LIPJ records (editionYear {ed[:10]}); no later amendment day recorded"
        if op:
            return datetime.date.fromisoformat(op[:10]), f"operational date LIPJ records (document.operationalDate {op[:10]}); no amendment day recorded"
        p = it["published"][:10]
        return datetime.date.fromisoformat(p), f"no date recorded; the day LIPJ published the text ({p})"
    d = date_from_text(it["text"])
    num = act_number(it["title"], it["fname"])
    if d and (not num or abs(d.year - num[1]) <= 1):
        return d, "commencement day in square brackets at the head of the Act's text"
    a = assent_from_text(it["text"])
    if a and (not num or abs(a.year - num[1]) <= 1):
        return a, "day of the Governor-General's assent printed at the head of the Act (no commencement day given in the text)"
    if num:
        return datetime.date(num[1], 12, 31), f"31 December of the Act's year ({num[1]}), a placeholder: the text states no day LIPJ's reader could find"
    op = doc.get("operationalDate")
    if op:
        return datetime.date.fromisoformat(op[:10]), f"operational date LIPJ records ({op[:10]})"
    return None, None


def done_ids(repo):
    r = subprocess.run(["git", "-C", repo, "log", "--format=%(trailers:key=Lipj-record,valueonly,separator=%x2C)", "main"],
                       capture_output=True, text=True, encoding="utf-8")
    return {int(x) for x in re.findall(r"\d+", r.stdout)}


def main():
    repo = sys.argv[1]
    cats = [129, 131, 141, 130]
    if "--categories" in sys.argv:
        cats = [int(x) for x in sys.argv[sys.argv.index("--categories") + 1].split(",")]
    have = done_ids(repo)
    items = [i for i in plan(cats) if i["id"] not in have]
    used = set()
    # existing folders in HEAD
    ls = subprocess.run(["git", "-C", repo, "ls-tree", "-d", "--name-only", "-r", "main"], capture_output=True, text=True).stdout
    used |= set(ls.split())
    rows = []
    for it in items:
        d, basis = dating(it)
        if d is None:
            HELD.append((it["cat"], it["id"], it["title"], "no date: no number/year in the title or file name and no commencement day in the text"))
            continue
        if d > TODAY:
            HELD.append((it["cat"], it["id"], it["title"], f"day {iso(d)} is after the build day ({basis})"))
            continue
        files = None if it["cat"] == 131 else split_sections(it["text"])
        it["whole"] = files is None
        if files is None and it["cat"] == 131:
            files = [(f"page-{k + 1:03d}.md", t.strip()) for k, t in enumerate(it["pagetexts"]) if t.strip()]
            it["whole"] = False
            it["paged"] = True
        if files is None:
            files = [("text.md", it["text"].strip())]
        base = FOLDER[it["cat"]]
        if it["cat"] in (130, 141):
            num = act_number(it["title"], it["fname"])
            name = f"{num[1]}-{num[0]:03d}-{slug(it['title'])}" if num else f"{d.year}-{slug(it['title'])}"
        else:
            name = slug(it["title"])
        folder = f"{base}/{name}"
        if folder in used:
            folder = f"{folder}-{it['id']}"
        used.add(folder)
        rows.append((d, it, basis, folder, files))
    rows.sort(key=lambda r: (r[0], r[3]))
    parent = subprocess.run(["git", "-C", repo, "rev-parse", "main"], capture_output=True, text=True).stdout.strip()
    p = subprocess.Popen(["git", "-C", repo, "fast-import", "--quiet", "--done"], stdin=subprocess.PIPE)
    w = p.stdin
    def data(b):
        w.write(f"data {len(b)}\n".encode()); w.write(b); w.write(b"\n")
    first = True
    for seq, (d, it, basis, folder, files) in enumerate(rows):
        cat = it["cat"]
        if cat in (130, 141):
            num = act_number(it["title"], it["fname"])
            author = f"Act {num[0]} of {num[1]}" if num else it["title"]
            email = f"act-{num[1]}-{num[0]}@japarliament.gov.jm.invalid" if num else f"lipj-{it['id']}@lipj.gov.jm.invalid"
            kind = "enactment"
            what = "as passed"
        else:
            author = f"Revised Laws of Jamaica, as amended to {iso(d)}"
            email = f"revised-laws-{iso(d)}@lipj.gov.jm.invalid"
            kind = "publisher"
            what = "consolidated revision" if cat == 129 else "subsidiary legislation under it, consolidated"
        subj = f"{it['title']}: {what}, {iso(d)}"
        body = (f"{it['title']} ({what}), as the Legal Information Portal of Jamaica publishes it, {it['npages']} pages.\n"
                f"The text is the portal's own machine-read text of its page scans, as served; it is not checked\n"
                f"against the printed page. {'One file: the reader found no section numbering to split on.' if it['whole'] else (f'{len(files)} files, one per page: the record bundles several instruments whose sections restart.' if it.get('paged') else f'{len(files)} files: one per section, the front matter and each schedule.')}\n\n"
                f"Kind: {kind}\nIn-force: {iso(d)}\nIn-force-basis: {basis}\nText-source: LIPJ machine-read text (publisher OCR), not a text layer\n"
                f"Lipj-record: {it['id']}\nSource: {SITE}/record/{it['id']}\n" + (f"Source-pdf: {it['url']}\n" if it["url"] else ""))
        msg = (subj + "\n\n" + body).encode("utf-8")
        w.write(b"commit refs/heads/main\n")
        when = git_when(d, seq)
        w.write(f"author {author} <{email}> {when}\ncommitter Lexifina <jamaica-law@lexifina.com> {when}\n".encode("utf-8"))
        data(msg)
        if first:
            w.write(f"from {parent}\n".encode()); first = False
        for name, txt in files:
            b = (txt.strip() + "\n").encode("utf-8")
            w.write(f"M 100644 inline {folder}/{name}\n".encode("utf-8")); data(b)
        w.write(b"\n")
    w.write(b"done\n"); w.close(); p.wait()
    with open(os.path.join(ROOT, "held.json"), "w", encoding="utf-8") as f:
        json.dump(HELD, f, ensure_ascii=False, indent=1)
    whole = sum(1 for r in rows if r[1]["whole"])
    print(f"committed {len(rows)} records ({whole} as one file); held {len(HELD)}; fast-import rc {p.returncode}")


if __name__ == "__main__":
    main()
