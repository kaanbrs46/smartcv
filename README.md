# SmartCV

A local resume-to-job comparison tool using transparent NLP-style keyword extraction and weighted lexical coverage. No paid LLM API or external resume processing service is required.

## Highlights

- Paste resume text or upload a text-based PDF (3 MB, 15 pages maximum).
- Compare a job description against normalized terms and a small alias dictionary.
- Inspect matched/missing terms and evidence-based resume suggestions.
- Responsive interface, OpenAPI documentation, input validation and automated tests.

## Quick start

```bash
python -m venv .venv
# Activate .venv (Windows: .venv\Scripts\Activate.ps1; Unix: source .venv/bin/activate)
pip install -r requirements-dev.txt
python -m uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000 and select **Try example**. API docs: `/docs`.

```bash
python -m pytest -q
docker build -t smartcv .
docker run --rm -p 127.0.0.1:8000:8000 smartcv
```

## How it works

Tokenizer → stop-word filtering → alias normalization → job term frequency → weighted coverage. Each unique job term contributes `1 + ln(frequency)`. The score is the sum of matched job term weights divided by all job term weights, times 100. Repeating words in the resume does not increase coverage. Results are computed in memory and not saved by the app.

| Endpoint | Function |
|---|---|
| `POST /api/analyze` | JSON `{cv, job}` comparison |
| `POST /api/analyze/pdf` | Multipart `{file, job}` comparison |

## Tradeoffs

This is a learning project, not an ATS simulation, a hiring predictor or a trained AI model. English tokenization is intentionally simple; context, synonyms beyond the alias list, and semantic proficiency are not evaluated. Scanned PDFs require separate OCR. Run locally; an internet-facing service would need authentication, rate limiting, isolated PDF processing and upload limits at the reverse proxy.

## Next steps

Add phrase-level matching, a labeled evaluation dataset and optional semantic matching using embeddings; compare the results with this lexical baseline.
