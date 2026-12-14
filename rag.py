#!/usr/bin/env python3
"""
RAG-ANYTHING - Working edition, small scale.
Our own small implementation, inspired by the idea of multimodal RAG.
No upstream code is used. Pure Python standard library only.

What it does:
- Indexes text documents (.md), table rows (.csv) and image captions /
  descriptions (images.json) in ONE TF-IDF index, each chunk tagged
  with its modality: text, table, or image.
- A query returns ranked passages across all modalities.
- The answer is extractive: the best passages are quoted with source
  citations (file + modality). There is no generative LLM in this edition.
- Images are retrieved through their captions/descriptions, not by a
  vision model. That limit is stated honestly in the README.

Usage:
  python3 rag.py --build          # build and save index.json
  python3 rag.py "your question"  # answer a question
"""
import csv, json, math, os, re, sys
from collections import Counter, defaultdict

BASE = os.path.dirname(os.path.abspath(__file__))
LIB = os.path.join(BASE, "library")
INDEX_PATH = os.path.join(BASE, "index.json")

STOP = set("""a an the is are was were be been of to in on at for and or by with from as it its
this that these those what which who when where how why can do does should would i you we they he she
about into per""".split())

def tokens(text):
    return [t for t in re.findall(r"[a-z0-9]+", text.lower()) if t not in STOP and len(t) > 1 or t.isdigit()]

def chunk_markdown(path):
    text = open(path, encoding="utf-8").read()
    chunks, heading, buf = [], "", []
    def flush():
        body = " ".join(x.strip() for x in buf if x.strip())
        if body:
            chunks.append((heading, body))
    for line in text.splitlines():
        if line.startswith("#"):
            flush(); buf = []
            heading = line.lstrip("# ").strip()
        else:
            buf.append(line)
    flush()
    return chunks

def load_documents():
    docs = []  # each: {source, modality, title, text}
    for name in sorted(os.listdir(LIB)):
        if name.endswith(".md"):
            for heading, body in chunk_markdown(os.path.join(LIB, name)):
                docs.append({"source": name, "modality": "text",
                             "title": heading, "text": body})
    csv_path = os.path.join(LIB, "data", "festival_schedule.csv")
    if os.path.exists(csv_path):
        with open(csv_path, newline="", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                text = (f"At {row['time']}, on the {row['stage']}, "
                        f"{row['performer']} presents: {row['act']}.")
                docs.append({"source": "data/festival_schedule.csv", "modality": "table",
                             "title": f"{row['performer']} ({row['time']})", "text": text})
    img_json = os.path.join(LIB, "images.json")
    if os.path.exists(img_json):
        for e in json.load(open(img_json, encoding="utf-8")):
            docs.append({"source": e["file"], "modality": "image",
                         "title": e["caption"],
                         "text": e["caption"] + ". " + e["description"]})
    return docs

class Index:
    def __init__(self, docs):
        self.docs = docs
        self.N = len(docs)
        df = Counter()
        self.tf = []
        for d in docs:
            c = Counter(tokens(d["title"] + " " + d["text"]))
            self.tf.append(c)
            for t in c:
                df[t] += 1
        self.idf = {t: math.log((self.N + 1) / (n + 1)) + 1.0 for t, n in df.items()}
        self.vecs, self.norms = [], []
        for c in self.tf:
            v = {t: (1 + math.log(n)) * self.idf[t] for t, n in c.items()}
            self.vecs.append(v)
            self.norms.append(math.sqrt(sum(x * x for x in v.values())) or 1.0)

    def search(self, query, top_k=5):
        q = Counter(tokens(query))
        if not q:
            return []
        qv = {t: (1 + math.log(n)) * self.idf.get(t, math.log(self.N + 1) + 1.0)
              for t, n in q.items()}
        qn = math.sqrt(sum(x * x for x in qv.values())) or 1.0
        scored = []
        for i, v in enumerate(self.vecs):
            s = sum(qv[t] * v.get(t, 0.0) for t in qv) / (qn * self.norms[i])
            if s > 0:
                scored.append((s, i))
        scored.sort(reverse=True)
        return [(s, self.docs[i]) for s, i in scored[:top_k]]

    def save(self, path=INDEX_PATH):
        data = {"documents": self.docs,
                "note": "TF-IDF vectors are rebuilt in memory on each run; this file stores the indexed passages for inspection."}
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        return path

def build_index():
    return Index(load_documents())

def answer(query, top_k=3):
    idx = build_index()
    results = idx.search(query, top_k=top_k)
    if not results:
        return "No matching passage was found in the library.", []
    lines = [f"Question: {query}", "", "Answer (composed from the best retrieved passages):"]
    for s, d in results:
        lines.append(f'- "{d["text"]}"')
    lines += ["", "Sources:"]
    for s, d in results:
        lines.append(f"- {d['source']} [{d['modality']}] — {d['title']} (score {s:.3f})")
    return "\n".join(lines), results

def main(argv):
    if "--build" in argv:
        idx = build_index(); idx.save()
        counts = Counter(d["modality"] for d in idx.docs)
        print(f"Built index: {idx.N} passages " +
              ", ".join(f"{k}={v}" for k, v in sorted(counts.items())) +
              f" -> {INDEX_PATH}")
        return 0
    if not argv:
        print(__doc__); return 1
    text, _ = answer(" ".join(argv))
    print(text)
    return 0

if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
