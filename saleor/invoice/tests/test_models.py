from unittest.mock import Mock, patch

from ..models import Invoice


def test_invoice_url_returns_external_url_when_no_file():
    # given
    invoice = Invoice.__new__(Invoice)
    invoice.invoice_file = ""
    invoice.external_url = "https://example.com/invoice.pdf"

    # when
    url = invoice.url

    # then
    assert url == "https://example.com/invoice.pdf"


def test_invoice_url_returns_file_url_when_file_exists():
    # given
    invoice = Invoice.__new__(Invoice)
    mock_file = Mock()
    mock_file.url = "/media/invoices/test.pdf"
    mock_file.__bool__ = Mock(return_value=True)
    invoice.invoice_file = mock_file
    invoice.external_url = "https://example.com/external.pdf"

    # when
    with patch(
        "saleor.invoice.models.build_absolute_uri",
        return_value="http://localhost/media/invoices/test.pdf",
    ):
        url = invoice.url

    # then
    assert url == "http://localhost/media/invoices/test.pdf"


def test_invoice_url_setter_sets_external_url():
    # given
    invoice = Invoice.__new__(Invoice)

    # when
    invoice.url = "https://new-url.com/invoice.pdf"

    # then
    assert invoice.external_url == "https://new-url.com/invoice.pdf"


def test_update_invoice_sets_number():
    # given
    invoice = Invoice.__new__(Invoice)
    invoice.number = "OLD-001"
    invoice.external_url = None

    # when
    invoice.update_invoice(number="NEW-001")

    # then
    assert invoice.number == "NEW-001"
    assert invoice.external_url is None


def test_update_invoice_sets_url():
    # given
    invoice = Invoice.__new__(Invoice)
    invoice.number = "INV-001"
    invoice.external_url = None

    # when
    invoice.update_invoice(url="https://example.com/updated.pdf")

    # then
    assert invoice.number == "INV-001"
    assert invoice.external_url == "https://example.com/updated.pdf"


def test_update_invoice_sets_both():
    # given
    invoice = Invoice.__new__(Invoice)
    invoice.number = None
    invoice.external_url = None

    # when
    invoice.update_invoice(number="INV-002", url="https://example.com/new.pdf")

    # then
    assert invoice.number == "INV-002"
    assert invoice.external_url == "https://example.com/new.pdf"


def test_update_invoice_none_values_do_not_overwrite():
    # given
    invoice = Invoice.__new__(Invoice)
    invoice.number = "INV-001"
    invoice.external_url = "https://example.com/old.pdf"

    # when
    invoice.update_invoice(number=None, url=None)

    # then
    assert invoice.number == "INV-001"
    assert invoice.external_url == "https://example.com/old.pdf"
