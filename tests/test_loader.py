from datetime import date

import pytest

from app.loader import load_postings
from app.models import Posting

CSV_HEADER = (
    "company,title,url,grad_window_quote,includes_2027_12,"
    "auth_quote,accepts_pre_opt,accepts_cpt,"
    "offers_sponsorship,posting_status,collected_at\n"
)

def test_load_valid_posting(tmp_path):
    file = tmp_path / "postings.csv"
    file.write_text(
        CSV_HEADER +
        "Google,SWE Intern,https://example.com/job,"
        "December 2027,yes,,not_stated,not_stated,not_stated,open,2026-12-15\n",
        encoding="utf-8")

    postings = load_postings(file)

    assert len(postings) == 1
    assert isinstance(postings[0], Posting)
    assert postings[0].company == "Google"
    assert postings[0].auth_quote is None
    assert postings[0].collected_at == date(2026, 12, 15)
    assert postings[0].accepts_pre_opt == "not_stated"
    assert postings[0].accepts_cpt == "not_stated"
    assert postings[0].offers_sponsorship == "not_stated"

def test_invalid_posting(tmp_path):
    file = tmp_path / "invalid_postings.csv"
    file.write_text(
        CSV_HEADER +
        "Google,SWE Intern,https://example.com/job,"
        "December 2027,yess,,not_stated,not_stated,not_stated,open,2026-12-15\n",
        encoding="utf-8")

    with pytest.raises(ValueError) as exc_info:
        load_postings(file)

    assert "line 2" in str(exc_info.value)
    assert "includes_2027_12" in str(exc_info.value)

def test_load_header_only(tmp_path):
    file = tmp_path / "header_only.csv"
    file.write_text(CSV_HEADER, encoding="utf-8")

    postings = load_postings(file)
    assert postings == []

def test_load_empty_file(tmp_path):
    file = tmp_path / "empty.csv"
    file.write_text("", encoding="utf-8")

    with pytest.raises(ValueError):
        load_postings(file)

def test_missing_required_column(tmp_path):
    file = tmp_path / "missing_header.csv"
    missing_header = CSV_HEADER.replace("url,", "")
    file.write_text(missing_header, encoding="utf-8")

    with pytest.raises(ValueError) as exc_info:
        load_postings(file)

    assert "url" in str(exc_info.value)

def test_cpt_does_not_imply_sponsorship(tmp_path):
    file = tmp_path / "cpt_does_not_imply_sponsorship.csv"
    file.write_text(CSV_HEADER +
        "DoorDash,SWE Intern,https://example.com/doordash,"
        "December 2027,yes,F-1 students are eligible if they are using Curricular Practical Training (CPT),"
        "not_stated,yes,not_stated,open,2026-12-15\n",
        encoding="utf-8")
    postings = load_postings(file)

    assert len(postings) == 1
    assert postings[0].collected_at == date(2026, 12, 15)
    assert postings[0].accepts_pre_opt == "not_stated"
    assert postings[0].accepts_cpt == "yes"
    assert postings[0].offers_sponsorship == "not_stated"
    assert postings[0].auth_quote == "F-1 students are eligible if they are using Curricular Practical Training (CPT)"

def test_real_posting_csv_loads():
    postings = load_postings()
    assert len(postings) > 0
    for posting in postings:
        assert isinstance(posting, Posting)

def test_missing_fields_in_row(tmp_path):
    file = tmp_path / "missing_fields.csv"
    file.write_text(
        CSV_HEADER +
        "Google,SWE Intern,https://example.com/job,"
        "December 2027,yes\n",
        encoding="utf-8"
    )

    with pytest.raises(ValueError) as exc_info:
        load_postings(file)

    assert "line 2" in str(exc_info.value)
    assert "Missing fields" in str(exc_info.value)