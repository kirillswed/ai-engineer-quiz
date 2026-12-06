"""Check the questions in src/questions/*.json and build index.html from src/template.html.

Usage:
    python build.py          # check only
    python build.py --write  # check and write index.html
"""
import collections
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent
TEMPLATE = ROOT / "src" / "template.html"
QUESTIONS = ROOT / "src" / "questions"
OUT = ROOT / "index.html"
PLACEHOLDER = "/*DATA*/[]"
TOPICS = {"ml", "nn", "tensors", "pytorch", "tf", "weights", "hf",
          "tokens", "transformer", "lmtypes", "training", "inference",
          "llm", "agents", "frameworks", "mcp", "multi", "cost",
          "rag", "evals", "safety", "azure", "backend", "design"}
FIELDS = ("id", "topic", "level", "q", "opts", "a", "why", "en", "q_en", "opts_en", "why_en")


def load():
    data = []
    for path in sorted(QUESTIONS.glob("*.json")):
        data += json.loads(path.read_text(encoding="utf-8"))
    return data


def check(data):
    problems = []
    for qid, count in collections.Counter(d.get("id") for d in data).items():
        if count > 1:
            problems.append(f"duplicate id {qid}")
    for d in data:
        qid = d.get("id")
        problems += [f"{qid}: missing {f}" for f in FIELDS if f not in d]
        if d.get("topic") not in TOPICS:
            problems.append(f"{qid}: unknown topic {d.get('topic')}")
        if d.get("level") not in (1, 2, 3):
            problems.append(f"{qid}: level must be 1, 2 or 3")
        for field in ("opts", "opts_en"):
            opts = d.get(field, [])
            if (not isinstance(opts, list) or len(opts) != 4 or len(set(opts)) != 4
                    or not all(isinstance(o, str) and o.strip() for o in opts)):
                problems.append(f"{qid}: {field} needs 4 different non-empty options")
        if d.get("a") not in (0, 1, 2, 3):
            problems.append(f"{qid}: a must be 0-3")
        problems += [f"{qid}: empty {f}" for f in ("q", "why", "en", "q_en", "why_en")
                     if not str(d.get(f, "")).strip()]
    return problems


def main():
    data = load()
    problems = check(data)
    print("questions:", len(data))
    print("topics:", dict(collections.Counter(d.get("topic") for d in data)))
    if problems:
        print("problems:", *problems, sep="\n  ")
        sys.exit(1)
    print("problems: none")
    if "--write" in sys.argv:
        template = TEMPLATE.read_text(encoding="utf-8")
        if PLACEHOLDER not in template:
            sys.exit(f"{PLACEHOLDER} not found in {TEMPLATE}")
        js = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
        OUT.write_text(template.replace(PLACEHOLDER, js), encoding="utf-8")
        print("written", OUT.name, OUT.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
