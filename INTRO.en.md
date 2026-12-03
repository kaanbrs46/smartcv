# SmartCV

SmartCV compares the terms in a résumé with those in a job description. It helps you see which skills your résumé mentions explicitly and which terms from the job posting are missing.

## What you can do

- Paste résumé text or upload a PDF with selectable text.
- Enter a job description to see a match score and lists of matched and missing terms.
- Use the suggestions to identify parts of your résumé worth reviewing.

## How it works

FastAPI receives the text and uses pypdf to extract text from uploaded PDFs. The score uses TF-IDF and cosine similarity. English and Turkish text are supported. Scanned PDFs require a separate OCR step.

See the [README](README.md) for setup and testing instructions.
