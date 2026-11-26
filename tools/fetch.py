"""Fetch every LIPJ record (metadata, document fields, portal text per page) into cache/records/<id>.json.
Five requests in flight at most; backs off on 429/5xx; never retries a 401/403."""
import json, os, sys, time, threading, requests
from concurrent.futures import ThreadPoolExecutor
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = "https://lipj.gov.jm/cms/api"
H = {"User-Agent": "Mozilla/5.0 (compatible; lexifina-law-archive; +https://github.com/lexifina)"}
Q = ("populate[sourceFile][fields][0]=name&populate[sourceFile][fields][1]=url&populate[sourceFile][fields][2]=size"
     "&populate[document][populate]=true&populate[ocr][fields][0]=text&populate[ocr][fields][1]=pageNumber"
     "&populate[relatedRecords][fields][0]=shortTitle&populate[legalAreas][fields][0]=title")
LOG = os.path.join(ROOT, "progress.log")
lock = threading.Lock()
stop = threading.Event()
def log(m):
    with lock, open(LOG, "a", encoding="utf-8") as f:
        f.write(time.strftime("%Y-%m-%dT%H:%M:%S ") + m + "\n")
def get(url):
    delay = 5
    for a in range(8):
        if stop.is_set(): return None
        try:
            r = requests.get(url, headers=H, timeout=120)
        except Exception as e:
            log(f"net {e!r} {url}"); time.sleep(delay); delay *= 2; continue
        if r.status_code == 200: return r
        if r.status_code in (401, 403):
            log(f"STOP {r.status_code} {url}"); stop.set(); return None
        if r.status_code == 404: return r
        log(f"{r.status_code} backoff {delay}s {url}"); time.sleep(delay); delay = min(delay * 2, 300)
    return None
def main():
    cats = json.load(open(os.path.join(ROOT, "cache", "categories.json"), encoding="utf-8"))
    want = [int(x) for x in sys.argv[1].split(",")]
    ids = []
    for c in cats["data"]:
        if c["id"] in want:
            ids += [(c["id"], r["id"]) for r in c["attributes"]["records"]["data"]]
    todo = [(c, i) for c, i in ids if not os.path.exists(os.path.join(ROOT, "cache", "records", f"{i}.json"))]
    log(f"fetch start: {len(ids)} records, {len(todo)} to fetch")
    done = [0]
    def one(ci):
        c, i = ci
        r = get(f"{B}/records/{i}?{Q}")
        if r is None: return
        p = os.path.join(ROOT, "cache", "records", f"{i}.json")
        d = r.json() if r.status_code == 200 else {"status": r.status_code}
        d["_category"] = c
        with open(p + ".tmp", "w", encoding="utf-8") as f: json.dump(d, f, ensure_ascii=False)
        os.replace(p + ".tmp", p)
        with lock:
            done[0] += 1
            n = done[0]
        if n % 50 == 0: log(f"fetched {n}/{len(todo)}")
    with ThreadPoolExecutor(5) as ex: list(ex.map(one, todo))
    log(f"fetch done: {done[0]} fetched" + (" (stopped)" if stop.is_set() else ""))
main()
