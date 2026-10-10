# Invoice Mind

[English](#english) | [Türkçe](#türkçe) | [Deutsch](#deutsch)

---

<a name="english"></a>
## English

**Explainable invoice-text parsing API.** It extracts vendor, invoice number, dates, amounts, tax, currency and confidence from normalized text.

### Purpose
Provide a baseline API for parsing invoice text into structured fields.

### Verified Features
- `POST /api/v1/invoices/parse` endpoint accepting a `text` field.
- Extraction of vendor, invoice number, dates, amounts, tax, currency, and confidence.
- Explainable output (confidence scores).

### Stack
- Python (as indicated by `pyproject.toml`).
- Application entry point: `app.main:app` served with Uvicorn.
- Docker & Docker Compose (`compose.yaml`, `Dockerfile`).
- Testing with `pytest` (`tests/test_api.py`).
- CI workflow (`.github/workflows/ci.yml`).

### Setup & Usage
```bash
pip install -e ".[dev]"
uvicorn app.main:app --reload
```
Or with Docker:
```bash
docker compose up --build
```

### Testing
```bash
pytest -q
```

### Limitations
- This is a parsing baseline, not accounting advice.
- Expects normalized text input; OCR, review queue, encrypted storage, PostgreSQL, or LLM adapter are potential extensions.

### License
See the `LICENSE` file.

---

<a name="türkçe"></a>
## Türkçe

**Açıklanabilir fatura metni ayrıştırma API'si.** Normalleştirilmiş metinden satıcı, fatura numarası, tarihler, tutarlar, vergi, para birimi ve güvenilirlik çıkarır.

### Amaç
Fatura metnini yapılandırılmış alanlara dönüştüren temel bir API sağlamak.

### Doğrulanmış Özellikler
- `POST /api/v1/invoices/parse` uç noktası, `text` alanı kabul eder.
- Satıcı, fatura numarası, tarihler, tutarlar, vergi, para birimi ve güvenilirlik çıkarımı.
- Açıklanabilir çıktı (güvenilirlik puanları).

### Yığın
- Python (`pyproject.toml` ile gösterilir).
- Uygulama giriş noktası: `app.main:app`, Uvicorn ile sunulur.
- Docker ve Docker Compose (`compose.yaml`, `Dockerfile`).
- Testler `pytest` ile (`tests/test_api.py`).
- CI iş akışı (`.github/workflows/ci.yml`).

### Kurulum & Kullanım
```bash
pip install -e ".[dev]"
uvicorn app.main:app --reload
```
Docker ile:
```bash
docker compose up --build
```

### Test
```bash
pytest -q
```

### Sınırlamalar
- Bu, muhasebe tavsiyesi olmayan bir ayrıştırma temeliidir.
- Normalleştirilmiş metin girişi bekler; OCR, inceleme kuyruğu, şifreli depolama, PostgreSQL veya LLM adaptörü potansiyel uzantılardır.

### Lisans
`LICENSE` dosyasına bakın.

---

<a name="deutsch"></a>
## Deutsch

**Erklärbare API zum Parsen von Rechnungstexten.** Sie extrahiert Lieferant, Rechnungsnummer, Daten, Beträge, Steuer, Währung und Konfidenz aus normalisiertem Text.

### Zweck
Eine Basis-API zum Parsen von Rechnungstexten in strukturierte Felder bereitstellen.

### Verifizierte Funktionen
- Endpunkt `POST /api/v1/invoices/parse` akzeptiert ein Feld `text`.
- Extraktion von Lieferant, Rechnungsnummer, Daten, Beträgen, Steuer, Währung und Konfidenz.
- Erklärbare Ausgabe (Konfidenzwerte).

### Stack
- Python (wie durch `pyproject.toml` angegeben).
- Anwendungs-Einstiegspunkt: `app.main:app`, ausgeführt mit Uvicorn.
- Docker & Docker Compose (`compose.yaml`, `Dockerfile`).
- Tests mit `pytest` (`tests/test_api.py`).
- CI-Workflow (`.github/workflows/ci.yml`).

### Einrichtung & Nutzung
```bash
pip install -e ".[dev]"
uvicorn app.main:app --reload
```
Oder mit Docker:
```bash
docker compose up --build
```

### Tests
```bash
pytest -q
```

### Einschränkungen
- Dies ist ein Parsing-Baseline, keine Buchhaltungsberatung.
- Erwartet normalisierten Texteingang; OCR, Prüfwarteschlange, verschlüsselter Speicher, PostgreSQL oder ein optionaler LLM-Adapter sind mögliche Erweiterungen.

### Lizenz
Siehe die Datei `LICENSE`.
