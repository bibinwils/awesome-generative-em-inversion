"""Count records matching each survey query on arXiv and OpenAlex (standard library only).

Usage: python3 search_counts.py queries.json [--since 2021-01-01] [--until 2026-12-16] [--out counts.csv]
queries.json: {"queries": [{"id": "Q1", "arxiv": "<arXiv API search_query>", "openalex": "<OpenAlex search string>"}, ...]}
Reproduces the number of records each query returns per source within the chosen date window."""
import json, sys, time, urllib.parse, urllib.request, re, csv, argparse

ap = argparse.ArgumentParser()
ap.add_argument("queries"); ap.add_argument("--since", default="2021-01-01"); ap.add_argument("--until", default="2026-12-16")
ap.add_argument("--out", default="search-counts.csv")
a = ap.parse_args()
Q = json.load(open(a.queries))["queries"]
s0, s1 = a.since.replace("-", "") + "0000", a.until.replace("-", "") + "2359"

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "survey-search-counts/1.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode("utf-8")

rows = []
for q in Q:
    n_arxiv = n_oa = ""
    if q.get("arxiv"):
        sq = f"({q['arxiv']}) AND submittedDate:[{s0} TO {s1}]"
        xml = get("https://export.arxiv.org/api/query?" + urllib.parse.urlencode({"search_query": sq, "max_results": 0}))
        m = re.search(r"<opensearch:totalResults[^>]*>(\d+)<", xml); n_arxiv = int(m.group(1)) if m else "?"
        time.sleep(3.1)  # arXiv API etiquette
    if q.get("openalex"):
        url = "https://api.openalex.org/works?" + urllib.parse.urlencode({
            "search": q["openalex"], "per-page": 1,
            "filter": f"from_publication_date:{a.since},to_publication_date:{a.until}"})
        n_oa = json.loads(get(url))["meta"]["count"]
        time.sleep(0.5)
    rows.append({"id": q["id"], "arxiv_query": q.get("arxiv", ""), "arxiv_records": n_arxiv,
                 "openalex_query": q.get("openalex", ""), "openalex_records": n_oa})
    print(f"{q['id']}: arXiv {n_arxiv}, OpenAlex {n_oa}")
with open(a.out, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print("written", a.out, "| searched", a.since, "to", a.until)
