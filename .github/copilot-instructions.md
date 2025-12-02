Project: Real Estate IT Troubleshooter — Copilot Instructions

This repo implements a lightweight QA/KB system for real estate companies, mapping "problem descriptions" to "solutions" using sentence-transformers + FAISS. Focus areas: **printers, networks, servers, ethernet, WiFi, and software (Microsoft Office, Outlook, Tally, Quadra, etc.)**. The instructions below highlight the minimal, project-specific knowledge an AI coding agent needs to be productive.

1) Big picture
- **Purpose**: provide an API and CLI-like pipelines to build a domain-specific dataset, create embeddings, train a FAISS index, and serve ask/teach endpoints via FastAPI for real estate IT troubleshooting.
- **Domain**: real estate companies; problems: printer jams, network connectivity, WiFi/Ethernet failures, software crashes (Office, Outlook, Tally, Quadra), server issues.
- **Main components**: `pipeline/` (data prep, embeddings, index training), `models/` (embedding model wrapper, FAISS helpers, NLP cleaning), `utils/` (I/O, logging, scraping), `app/api.py` (FastAPI service), `main.py` (toy / legacy demo)
- **Data flow**: raw CSV (real estate IT problems) -> `pipeline/build_dataset.py` -> `data/cleaned_problems.csv` -> `pipeline/build_embeddings.py` -> `data/problem_embeddings.npy` -> `pipeline/train_index.py` -> `data/faiss_index.bin` -> served by `pipeline/troubleshoot.py` and `app/api.py`.

2) How the system answers and learns
- Query path: `app.api` -> `pipeline.chat_engine.ChatEngine` -> `pipeline.troubleshoot.get_answer` -> `models.embedding_model` + `models.faiss_index` -> returns solution or signals unknown.
- Learning path: `ChatEngine.teach` -> `pipeline.troubleshoot.incrementally_learn` appends a row to `data/cleaned_problems.csv`, computes embedding, adds to FAISS index (lightweight append), and saves `*.npy` and `*.bin` files.

3) Developer workflows (commands)
- Create virtualenv and install deps (Windows PowerShell):
  ```powershell
  python -m venv ai-env; ; ai-env\Scripts\Activate.ps1 ; pip install -r requirements.txt
  ```
- Build cleaned dataset (expects `data/raw_problems.csv`):
  ```powershell
  python pipeline\build_dataset.py
  ```
- Create embeddings:
  ```powershell
  python pipeline\build_embeddings.py
  ```
- Train FAISS index:
  ```powershell
  python pipeline\train_index.py
  ```
- Run API locally:
  ```powershell
  python -m uvicorn app.api:app --reload --port 8000
  ```

4) Project-specific patterns & conventions
- Embedding vectors are normalized and stored as `float32` NumPy arrays. FAISS uses `IndexFlatIP` (inner product) with pre-normalized vectors for cosine similarity (`models/faiss_index.py`).
- Text cleaning centralization: use `utils/text_cleaner.clean_text` (which wraps `models/nlp_preprocess.py`) so that all pipelines and runtime use identical preprocessing.
- Lazy loading: `pipeline/troubleshoot.py` lazily loads CSV, embeddings, index, and model on first call via `ensure_loaded()` — keep side-effects in mind when editing.
- Incremental learning: code appends to CSV and stacks embeddings without re-embedding entire dataset. Tests or maintenance tasks that expect reindexing must run `build_embeddings.py` + `train_index.py`.

5) Key files to read when making changes
- `pipeline/troubleshoot.py` — core query + incremental learn logic (thresholding behavior).
- `models/faiss_index.py` — index build/search/add/save/load semantics.
- `models/embedding_model.py` — SentenceTransformer wrapper and singleton pattern.
- `models/nlp_preprocess.py` — spacy usage and on-demand download helper.
- `app/api.py` — exposes `/ask` and `/teach` endpoints and a `/scrape_stackoverflow/` helper.

6) Integration & external dependencies
- Relies on `sentence-transformers`, `faiss-cpu`, and `spacy` (`en_core_web_sm`). The repo includes helper `ensure_spacy_model()` to download model when missing.
- `utils/web_scraper.fetch_questions` uses StackExchange API and returns titles + bodies; answers are not fetched by default — manual curation required.

7) Testing and debugging tips
- Logger: use `utils.get_logger(name)` to get uniform logs. Unit tests are not present; run scripts manually in order: build dataset -> build embeddings -> train index -> run API.
- If answers are unexpectedly unknown, check:
  - that `data/cleaned_problems.csv`, `data/problem_embeddings.npy`, and `data/faiss_index.bin` exist and are loadable
  - that embeddings are `float32` and normalized (see `models/faiss_index.py`)

8) Examples for quick edits
- To change similarity threshold default, update `pipeline/troubleshoot.get_answer` or `pipeline/chat_engine.ChatEngine.handle_message` (threshold default set to 0.5).
- To swap embedding model, change default in `models/embedding_model.get_model(model_name)` and re-run `pipeline/build_embeddings.py` + `pipeline/train_index.py`.

9) Domain-specific data structure
- Raw data CSV columns: `Problem Description` (e.g., "Printer HP LJ4015 not printing from Outlook"), `Solution` (e.g., "Clear print queue: Settings > Devices > Printers > queue > clear all").
- Category tags (optional): `Printers`, `Networks`, `Servers`, `Ethernet`, `WiFi`, `Microsoft Office`, `Outlook`, `Tally`, `Quadra`.
- Example problem-solution pairs:
  - Problem: "WiFi drops every hour" → Solution: "Restart router, check interference, update driver"
  - Problem: "Tally crashing on startup" → Solution: "Repair Tally installation: uninstall > clear AppData > reinstall"
  - Problem: "Outlook sync failing" → Solution: "Remove and re-add account, disable offline cache, check PST file"
  - Problem: "Printer queue stuck" → Solution: "Stop spooler service, clear C:\\Windows\\System32\\spool\\PRINTERS, restart spooler"

If anything is unclear or you'd like more detail (e.g., quickstart with sample data or adding tests), tell me which area to expand and I'll update this file.
