from datetime import date

import pytest

from app.loader import load_postings
from app.models import Posting

def test_load_valid_posting(tmp_path):
    file = tmp_path / "postings.csv"
    file.write_text(
        "company,title,url,grad_window_quote,includes_2027_12,"
        "auth_quote,auth_status,posting_status,collected_at\n"
        "Google,SWE Intern,https://example.com/job,"
        "December 2027,yes,,not_stated,open,2026-12-15\n",
        encoding="utf-8")

    postings = load_postings(file)

    assert len(postings) == 1
    assert isinstance(postings[0], Posting)
    assert postings[0].company == "Google"
    assert postings[0].auth_quote is None
    assert postings[0].collected_at == date(2026, 12, 15)

def test_invalid_posting(tmp_path):
    file = tmp_path / "invalid_postings.csv"
    file.write_text(
        "company,title,url,grad_window_quote,includes_2027_12,"
        "auth_quote,auth_status,posting_status,collected_at\n"
        "Google,SWE Intern,https://example.com/job,"
        "December 2027,yess,,not_stated,open,2026-12-15\n",
        encoding="utf-8")

    with pytest.raises(ValueError) as exc_info:
        load_postings(file)

    assert "line 2" in str(exc_info.value)
    assert "includes_2027_12" in str(exc_info.value)

def test_load_header_only(tmp_path):
    file = tmp_path / "header_only.csv"
    file.write_text(
        "company,title,url,grad_window_quote,includes_2027_12,"
        "auth_quote,auth_status,posting_status,collected_at\n",
        encoding="utf-8")

    postings = load_postings(file)
    assert postings == []

def test_load_empty_file(tmp_path):
    file = tmp_path / "empty.csv"
    file.write_text("", encoding="utf-8")

    with pytest.raises(ValueError):
        load_postings(file)

def test_missing_required_column(tmp_path):
    file = tmp_path / "missing_header.csv"
    file.write_text(
        "company,title,grad_window_quote,includes_2027_12,"
        "auth_quote,auth_status,posting_status,collected_at\n",
        encoding="utf-8")

    with pytest.raises(ValueError) as exc_info:
        load_postings(file)

    assert "url" in str(exc_info.value)