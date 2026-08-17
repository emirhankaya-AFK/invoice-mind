# Invoice Mind

[English](README.md) | [Türkçe](README_TR.md)

Normalleştirilmiş metinden tedarikçi, fatura numarası, tarih, tutar, vergi, para birimi ve güven skorunu çıkaran açıklanabilir API.

POST /api/v1/invoices/parse text alanı alır. Bu proje muhasebe tavsiyesi değil, ayrıştırma temelidir. Üretimde OCR, inceleme kuyruğu, şifreli depolama, PostgreSQL ve isteğe bağlı LLM adaptörü eklenir.

    pip install -e ".[dev]"
    uvicorn app.main:app --reload
    pytest -q

Docker: docker compose up --build.

