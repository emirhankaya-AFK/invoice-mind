from fastapi.testclient import TestClient

from app.main import create_app, parse_invoice


def test_invoice_parser_extracts_totals() -> None:
    result = parse_invoice(
        "Acme Ltd\nInvoice No: AC-42\nDate: 2026-08-17\nSubtotal: 100.00\nTax: 20.00\n"
        "Total: 120.00 USD"
    )
    assert result.invoice_number == "AC-42"
    assert result.total == 120
    assert result.confidence > 0.8


def test_parse_endpoint_validates_text() -> None:
    with TestClient(create_app()) as client:
        response = client.post("/api/v1/invoices/parse", json={"text": "short"})
    assert response.status_code == 422
