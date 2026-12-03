# SmartCV

[![CI](https://github.com/kaanbrs46/smartcv/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/kaanbrs46/smartcv/actions/workflows/ci.yml)

[English introduction](INTRO.en.md) · [Türkçe tanıtım](INTRO.tr.md)

Compare a résumé with a job description in English or Turkish. The result shows a similarity score and which job terms were matched or missed.

## Screenshot

![SmartCV résumé comparison results](docs/screenshot.png)

## Architecture

```mermaid
flowchart LR
    Browser[Text or PDF] --> API[FastAPI]
    API --> Extract[PDF text extraction]
    API --> Match[TF-IDF and cosine similarity]
    Extract --> Match
    Match --> Result[Score and terms]
```

## Run locally

With Python 3.12, create and activate a virtual environment and run `pip install -r requirements-dev.txt`. Start the app with `python -m uvicorn app.main:app --reload` and open http://127.0.0.1:8000. The sample button fills in demo text.

For Docker, run `docker build -t smartcv .` and `docker run --rm -p 127.0.0.1:8000:8000 smartcv`.

## How scoring works

The app normalizes Unicode, applies English or Turkish stop words, and canonicalizes common technical aliases. It calculates cosine similarity over two TF-IDF vectors. Résumé weights use binary term frequency so repeated keywords do not increase the score. The score uses both documents as its corpus and measures lexical similarity. Terms with distinct inflections can remain distinct. PDF uploads require extractable text.

## Tests

Run `python -m pytest -q` to check scoring, Turkish case normalization, request validation, and PDF extraction. API documentation is at `/docs`.

## License

[MIT](LICENSE)
