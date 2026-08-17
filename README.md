# Invoice Mind

[English](README.md) | [Türkçe](README_TR.md)

Explainable invoice-text parsing API. It extracts vendor, invoice number, dates, amounts, tax, currency and confidence from normalized text.

POST /api/v1/invoices/parse accepts a text field. This is a parsing baseline, not accounting advice. Production extensions include OCR, a review queue, encrypted object storage, PostgreSQL and an optional LLM adapter.

    pip install -e ".[dev]"
    uvicorn app.main:app --reload
    pytest -q

Docker: docker compose up --build.

