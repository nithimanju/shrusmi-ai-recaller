# Shrusmi — Plan, Boundaries and Learning Path

> **Shrusmi** (Shruti + Smriti, "heard, then remembered"): listen to your documents, explain them back, and find what you missed. It runs offline first.

This plan was reviewed from five angles: AI architect, AI system designer, AI recruiter, text-to-speech engineer and interview coach.

---

## 1. Verdict in one paragraph

The idea is good, but the scope you listed is five products in one:
- an audiobook player
- a speech app
- a "chat with your PDF" tool
- a document restructurer
- a voice assistant

Built all at once, it ends half-finished, with nothing to post. Instead, ship **one core loop** that works end to end and is *measured*: **listen → recall → graded feedback**. Add everything else as later releases, each one its own post. Recruiters remember a sharp, measured tool. They skip a broad list of half-built features.

---

## 2. Findings by role

### AI recruiter / hiring manager
- **"Chat with your PDF" (RAG) is saturated.** Thousands of repositories exist. Leading with it makes you look like everyone else. Use it as a feature, not as the headline.
- **What stands out in 2026:** evaluations with real numbers, offline and private design, clean provider abstractions, MCP integration, and a short demo video.
- A headline that gets noticed: *"Offline recall grader: 0.86 F1 at detecting missed points on 120 labelled answers, no API calls."* A number beats a feature list.
- Each release becomes one post (see section 6), so the reach builds up over time.

### AI architect
- Decisions come from **predictable models** (NLI and embeddings). Language models only *word* the feedback. This is defensible in interviews and testable.
- Design around **interfaces (ports)**: `TTSProvider`, `STTProvider`, `LLMProvider`, `Embedder`, `Grader`. Then "online and offline" is just configuration: Ollama locally, an API key optionally.
- **The document tree is the backbone.** The player, the grader, retrieval (RAG) and restructuring all use the same `Document → Section → Paragraph → Sentence` model. Build it first and build it well.

### AI system designer
- **Pipeline:**
  1. ingest
  2. normalize to Markdown
  3. section tree
  4. cache (audio, embeddings)
  5. serve (CLI, web, MCP)
- **Cache** text-to-speech audio per sentence, keyed by `hash(text + voice + speed)`, so it's generated once and played instantly afterwards.
- **Context budgeting:** grade per section and never send a whole file to a model.
- **Security:** treat document text as untrusted (prompt-injection tests), limit file sizes, bind to localhost by default, make MCP tools read-only, keep secrets out of the repo.
- **Hardware is a real constraint:** assume a CPU-only laptop. Pick small models (Kokoro-82M, whisper small or base, DeBERTa-v3-small via ONNX).

### Text-to-speech and speech-to-text engineer
- **TTS:** Kokoro-82M (Apache-2.0). Split text into sentences before synthesis, stream sentence by sentence, and highlight the sentence being read.
- **Hidden hard part: text cleanup before TTS.** Code blocks, tables, URLs, acronyms ("LLM", "RAG"), math and bullet symbols sound terrible when read raw. Budget time for a `speakable()` normalizer.
- **STT:** faster-whisper with voice-activity detection (VAD). Transcription errors flow into the grade, so grading must tolerate small wording mistakes. This is why spoken answers come *after* typed grading is solid.
- **Avoid Piper in the core.** It's GPL and would pull your license. Keep it as an optional plugin, if at all.

### Interview coach
- **The learning value is active recall plus spaced repetition**, not listening alone. Listening is passive.
- **Your list is missing the most important feature: the answer grader.** It's the reason the app exists; everything else supports it.
- **Grader output:** covered, missed, wrong, and *one* concrete improvement. Too much feedback goes unread.
- Add **review scheduling** (FSRS or simple intervals) later. It's what turns a tool into a habit.

---

## 3. What's missing from your list

| Missing | Why it matters |
|---|---|
| **Answer grader (NLI-based)** | It's the core product. Your list implies it but doesn't name it. |
| **Labelled evaluation set + metrics** | Your differentiator, and the number for your posts. |
| **One-sentence value statement + target user** | "Engineers preparing for interviews from their own notes." Focus beats breadth. |
| **License** | Apache-2.0. Check every model's license (Kokoro ✅, DeBERTa NLI ✅, Piper ❌ GPL). |
| **Text cleanup before TTS** | The biggest hidden cost in the audio experience. |
| **Install story** | `pip install shrusmi` + one command, so people actually try it. |
| **Demo content** | Ship a sample deck (for example, system-design notes) so the first run works with no setup. |
| **Privacy statement** | "Nothing leaves your machine by default." A selling point. |
| **Contributor docs** | `CONTRIBUTING.md`, good-first-issue labels. Needed if it's open source. |
| **Observability** | Log latency per stage (TTS, STT, grading). It gives you numbers for posts and interviews. |

---

## 4. Scope boundaries (the anti-overplanning rules)

**Rules**
1. **One release = one capability = one post.** If it can't be demoed in 60 seconds, it isn't a release.
2. **Timebox each release (about 2–3 weeks at about 10 hours a week).** When time runs out, cut scope, don't move the date.
3. **Learn just in time.** Study only what the current release needs (section 5).
4. **No new feature until the current release has tests passing and an evaluation number.**

**Out of scope until v1.0** (write these down; say no to them)
- mobile apps, user accounts, cloud hosting, multi-user
- fine-tuning or training your own models
- DOCX, EPUB, scanned PDFs (OCR), web URLs (Markdown and text-based PDF only at first)
- voice *commands* (the "speech executes actions" feature is v1.x)
- a polished UI framework (a plain HTML/JS page is enough)
- the Rust port

---

## 5. Releases and what to learn for each

| Release | Ships | Learn only this | Done when |
|---|---|---|---|
| **v0.1 — Recall grader** (CLI) | Markdown/PDF → section tree; type an answer → covered / missed / wrong | Python packaging (`uv`, `pyproject`), pytest, PDF/Markdown parsing, sentence splitting, embeddings, **NLI cross-encoders**, ONNX Runtime basics | 100+ labelled cases, precision/recall/F1 report, CI green |
| **v0.2 — Listen** (web player) | Section-aware Kokoro player, sentence highlighting, audio cache, `speakable()` cleanup | FastAPI, streaming audio, Kokoro, a little HTML/JS audio | Listen to a chapter, then answer it in the same page |
| **v0.3 — MCP + LLM feedback** | MCP server (`get_section`, `grade_answer`); optional Ollama feedback with JSON schema output; provider interface (local/API) | MCP Python SDK, Ollama structured output, prompt versioning, prompt-injection tests | Demo in Claude Desktop; injection tests pass |
| **v0.4 — Speak** | Spoken answers via faster-whisper + VAD | faster-whisper, VAD, word error rate (WER) | Grade quality with speech within ~5 F1 points of typed |
| **v0.5 — Ask & Restructure** | RAG Q&A over the file with citations; LLM turns unstructured text into sections | Chunking, hybrid retrieval (BM25 + vectors), reranking, retrieval evaluation | Answers cite sections; retrieval eval reported |
| **v1.0 — Habit** | Spaced-repetition review queue, packaging, docs, demo video | FSRS basics, release process | `pip install shrusmi` works on a clean machine |
| **v1.x — Voice commands** | "Next section", "quiz me", "repeat" | Intent parsing, tool calling | — |

---

## 6. Recording development status (your "test record")

- **`pytest` + GitHub Actions**, with a CI badge in the README.
- **`evals/` folder:** JSONL cases plus a script that writes `evals/reports/vX.Y.md` (precision, recall, F1, latency). Commit each report, so accuracy history lives in git.
- **`CHANGELOG.md`** following Keep a Changelog; tag every release.
- **A status table in the README:** feature | status (planned / in progress / shipped) | release.
- **`docs/decisions/`:** short architecture decision records (for example "why NLI over LLM-as-judge"). Good interview material.

---

## 7. Posting plan (reach)

| Release | Post angle |
|---|---|
| v0.1 | "I built an offline answer grader. Here's how accurate it really is." (with the number) |
| v0.2 | 60-second video: listen to notes → answer → instant gaps |
| v0.3 | "My study tool now plugs into Claude via MCP" plus the prompt-injection lesson |
| v0.4 | "Speaking answers: what speech recognition errors did to my grading accuracy" |
| v0.5 | "RAG that cites sections, and how I evaluated retrieval" |
| v1.0 | Launch: Show HN, r/LocalLLaMA, r/learnmachinelearning, LinkedIn, dev.to |

Every post should include **one number, one lesson learned and the repo link.**

---

## 8. Next action

Start **v0.1**: set up the repository skeleton (`uv`, `pyproject`, `src/shrusmi`, `tests/`, `evals/`), then build the document tree parser for Markdown.
