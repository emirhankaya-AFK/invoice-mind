import re
from datetime import date
from decimal import Decimal

from fastapi import FastAPI
from pydantic import BaseModel, Field


class InvoiceInput(BaseModel):
    text: str = Field(min_length=10, max_length=20_000)


class Invoice(BaseModel):
    vendor: str | None
    invoice_number: str | None
    invoice_date: date | None
    subtotal: Decimal | None
    tax: Decimal | None
    total: Decimal | None
    currency: str | None
    confidence: float


def money(text: str, label: str) -> Decimal | None:
    match = re.search(rf"\b{label}\b\s*[:=]?\s*([0-9.,]+)", text, re.I)
    if not match:
        return None
    value = match.group(1).replace(",", "")
    return Decimal(value)


def parse_invoice(text: str) -> Invoice:
    vendor = next((line.strip() for line in text.splitlines() if line.strip()), None)
    number_match = re.search(
        r"(?:invoice|fatura)\s*(?:no|number|#)?\s*[:#]?\s*([A-Z0-9-]+)", text, re.I
    )
    date_match = re.search(r"(20\d{2}-\d{2}-\d{2})", text)
    currency = next((code for code in ("USD", "EUR", "TRY", "GBP") if code in text.upper()), None)
    parsed_date = date.fromisoformat(date_match.group(1)) if date_match else None
    fields = [
        vendor,
        number_match,
        parsed_date,
        money(text, "subtotal"),
        money(text, "tax"),
        money(text, "total"),
    ]
    confidence = round(sum(value is not None for value in fields) / len(fields), 2)
    return Invoice(
        vendor=vendor,
        invoice_number=number_match.group(1) if number_match else None,
        invoice_date=parsed_date,
        subtotal=money(text, "subtotal"),
        tax=money(text, "tax"),
        total=money(text, "total"),
        currency=currency,
        confidence=confidence,
    )


def create_app() -> FastAPI:
    app = FastAPI(title="InvoiceMind", version="0.1.0")

    @app.get("/health")
    async def health() -> dict[str, str]:
        return {"status": "ok", "service": "invoice-mind"}

    @app.post("/api/v1/invoices/parse", response_model=Invoice)
    async def parse(payload: InvoiceInput) -> Invoice:
        return parse_invoice(payload.text)

    return app


app = create_app()
