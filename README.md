# Shrusmi

> **Listen to your documents. Explain them back. Find what you missed.** It runs offline first.

**Shrusmi** joins two Sanskrit words: **Shruti** (श्रुति, "that which is heard") and **Smriti** (स्मृति, "that which is remembered"). It follows the old oral way of learning: listen, recite, check.

Shrusmi turns your own documents (notes, PDFs, interview prep material) into an audio player that follows their sections. After each section, you explain it back in your own words. Shrusmi then tells you what you **covered**, what you **missed** and what you got **wrong**, without sending anything to the cloud.

> **Status:** early development. Nothing is released yet. See the [roadmap](#roadmap).

---

## Why

- **Listening is passive. Recall is what makes knowledge stick.** Most text-to-speech tools stop at reading aloud. Shrusmi closes the loop with active recall.
- **Private by default.** Your notes, voice and answers stay on your machine. Cloud models are optional, never required.
- **Measured, not guessed.** Grading uses predictable models (natural-language inference and embeddings), with a published, labelled test set and accuracy numbers for every release.

## Features

| Feature | Status | Release |
|---|---|---|
| Section-by-section audio player for your documents (Kokoro TTS) | 🛠️ In progress | v0.1 |
| Works on its own: built-in Docling parsing, no other services | 🛠️ In progress | v0.1 |
| Optional docs-to-insight source for large libraries | 🛠️ In progress | v0.1 |
| Sentence highlighting, speed control, resume where you left off | 🛠️ In progress | v0.1 |
| Text cleanup before speech (code, tables, acronyms, symbols) | 🛠️ In progress | v0.1 |
| Explain a section back (typed) → covered / missed / wrong, per key point | 📋 Planned | v0.2 |
| Browser-only demo, no install | 📋 Planned | v0.2 |
| Published accuracy report (precision / recall / F1) | 📋 Planned | v0.2 |
| MCP tools so Claude and other agents can quiz you | 📋 Planned | v0.3 |
| Optional written feedback from a local model (Ollama) or an API | 📋 Planned | v0.3 |
| Spoken answers (faster-whisper) | 📋 Planned | v0.4 |
| Questions about your document, answered with section citations | 📋 Planned | v0.5 |
| Spaced-repetition review queue | 📋 Planned | v1.0 |
| Voice commands ("next section", "quiz me") | 💭 Later | v1.x |

## How it works

```
 ┌─────────────────────────────── Shrusmi ─────────────────────────────────┐
 │                                                                         │
 │  DocumentSource ──► ReadingDocument (outline, sections, stable IDs)     │
 │   ├─ DocsToInsightSource: REST /v1 (default until v1.0)                 │
 │   └─ LocalSource: Docling in-process (planned after v1.0)               │
 │                                                                         │
 │  sentences → speakable() → Kokoro TTS → audio cache → web player        │
 │                                                     (sections, highlights)
 │        │ "explain this section back"                                    │
 │        ▼                                                                │
 │  key points → embedding filter → NLI grader → covered / missed / wrong  │
 │        └─► optional LLM feedback (Ollama or API)                        │
 │                                                                         │
 │  SQLite: progress · attempts · review schedule   job worker: audio ahead│
 │  MCP server for agents: quiz_me · grade_answer · due_reviews            │
 └─────────────────────────────────────────────────────────────────────────┘
```

- **Works on its own.** By default Shrusmi parses documents itself with Docling. No database or extra services are needed.
- **Scales with [docs-to-insight](https://github.com/nithimanju/docs-to-insight)** (optional). For large libraries, Shrusmi reads from docs-to-insight's REST API. docs-to-insight keeps the full Docling document as the source of truth and serves a reading view from it, separate from its search index.
- **Decisions come from predictable models.** The grader splits each section into key points and checks your answer against each one with natural-language inference. A language model, if enabled, only words the feedback.
- **MCP is for agents.** Claude Desktop, Claude Code or any agent can quiz you through Shrusmi's MCP server. The app itself uses plain function calls and REST.
- **Pluggable providers.** Document source, text-to-speech, speech-to-text, language model and embeddings sit behind interfaces, so offline or online is a configuration choice.

## Tech stack

| Area | Choice | License |
|---|---|---|
| Language | Python 3.12, `uv` | — |
| Document parsing | Docling (in-process, or via docs-to-insight) | MIT |
| Local state | SQLite | Public domain |
| Large-library search (optional) | docs-to-insight: Postgres + pgvector | PostgreSQL |
| Agent integration | Model Context Protocol (MCP) Python SDK | MIT |
| Tracing | OpenTelemetry | Apache-2.0 |
| Text-to-speech | Kokoro-82M via `kokoro-onnx` (server) or `kokoro-js` (browser) | Apache-2.0 |
| Speech-to-text | faster-whisper | MIT |
| Grading | DeBERTa-v3 NLI cross-encoder (ONNX) + sentence embeddings | Apache-2.0 |
| Optional LLM | Ollama (local) or a cloud API | — |
| Backend and UI | FastAPI + plain HTML/JS | MIT |

## Getting started

> Not usable yet. These are the intended steps for v0.1.

Until v1.0, Shrusmi needs [docs-to-insight](https://github.com/nithimanju/docs-to-insight) running. It parses and stores your documents.

```powershell
uv tool install shrusmi
```

```powershell
shrusmi serve --source-url http://localhost:8000
```

Then open the player, add a PDF or Markdown file, and press play. A `docker compose` file that starts both apps is planned. A standalone mode with no other services is planned after v1.0.

### Development setup

Local, with [uv](https://docs.astral.sh/uv/):

```powershell
uv sync --extra dev
```

```powershell
uv run pytest -q
```

In Docker (copy `.env.example` to `.env` first if you need to change `SHRUSMI_SOURCE_URL`):

```powershell
docker compose -f docker/dev/docker-compose.yml up -d --build
```

```powershell
docker compose -f docker/dev/docker-compose.yml exec dev pytest -q
```

## Roadmap

| Release | Theme | Done when |
|---|---|---|
| **v0.1** | Listen | One command plays a PDF section by section, with no other services |
| **v0.2** | Recall | 100+ labelled answers, F1 report published; browser demo live |
| **v0.3** | MCP + feedback | Claude quizzes you through MCP; prompt-injection tests pass |
| **v0.4** | Speak | Spoken-answer accuracy within ~5 F1 points of typed |
| **v0.5** | Ask | Answers cite sections; retrieval evaluation reported |
| **v1.0** | Habit | Review queue; `pip install shrusmi` works on a clean machine |

Contributors: working rules are in [CLAUDE.md](CLAUDE.md).

## Development status and quality

- **Tests:** `pytest`, run in GitHub Actions on every push.
- **Evaluations:** labelled cases in `evals/`. Each release commits a report to `evals/reports/` with precision, recall, F1 and latency.
- **Changes:** `CHANGELOG.md` (Keep a Changelog), one git tag per release.
- **Decisions:** recorded as short decision records, each with its context, options and reasons.
- **Tracing:** OpenTelemetry spans per stage; per-stage latency goes into each evaluation report.

## Privacy and security

- Nothing leaves your machine unless you turn on a cloud provider.
- Document text is treated as **untrusted data**. Prompt-injection cases are part of the test suite.
- MCP tools are read-only, except `grade_answer`, which only records your own attempt. Services bind to `localhost` by default.
- Uploaded files are parsed with size, page and time limits.
- A threat model will live in `SECURITY.md` (v0.3).
- No secrets in the repository. API keys come from environment variables.

## Contributing

Contributions are welcome once v0.1 lands. Issues labelled `good first issue` will be the easiest place to start. `CONTRIBUTING.md` is coming.

## License

Apache-2.0 (planned). Every bundled model and dependency is checked for a compatible license; GPL components stay optional plugins.
