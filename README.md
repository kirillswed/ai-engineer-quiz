# AI Engineer Quiz

**Open the quiz: https://kirillswed.github.io/ai-engineer-quiz/**

290 multiple-choice questions on how AI systems work and how they are built and run in practice. Topics: ML basics, how neural networks learn, tensors, PyTorch, TensorFlow and Keras, model weights, Hugging Face, tokens and embeddings, transformer and attention, kinds of language models, how LLMs are trained, LLM inference, LLM basics, agents and tool calling, SDKs and frameworks, MCP, multi-agent systems and memory, caching, cost and latency, RAG, evals, safety and security, Azure, Python and backend, production and system design.

Pick the topics and difficulty you need. After each answer you see why the right answer is right.

The quiz is in English and Russian. It picks the language from your browser; switch with RU | EN in the top corner.

## Where your progress is stored

Only in your browser, in `localStorage` (key `ai-engineer-quiz-v1`). Nothing is sent to a server. Each device and each browser keeps its own progress. Clearing site data or using a private window erases it.

## Adding or fixing questions

Questions live in `src/questions/*.json`. One question looks like this:

```json
{
  "id": "rag-01",
  "topic": "rag",
  "level": 1,
  "q": "Вопрос по-русски",
  "q_en": "The question in English",
  "opts": ["А", "Б", "В", "Г"],
  "opts_en": ["A", "B", "C", "D"],
  "a": 1,
  "why": "Объяснение",
  "why_en": "Explanation",
  "en": "A one-line English summary"
}
```

- `a` is the index of the correct option (0–3). It applies to both `opts` and `opts_en`, so keep the options in the same order in both languages.
- `level` is 1 (basic), 2 (intermediate) or 3 (senior).
- `en` is a one-line English summary kept in the data; the site does not show it.
- A new topic also needs its id in `TOPICS` in `build.py` and its Russian and English names in both `T` maps in `src/template.html`; the order of the `T` map is the order of the topics on the page.

After editing, rebuild the page:

```
python build.py --write
```

The script checks every question (including that both languages are filled in) and rewrites `index.html`, which GitHub Pages serves.
