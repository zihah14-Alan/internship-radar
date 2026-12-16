from datetime import date
from typing import Literal

from pydantic import BaseModel, HttpUrl

class Posting(BaseModel):
    company: str
    title: str
    url: HttpUrl
    grad_window_quote: str | None
    includes_2027_12: Literal["yes", "no", "unknown"]
    auth_quote: str | None
    auth_status: Literal[
        "accepts_opt_cpt_or_sponsorship",
        "not_stated",
        "not_fetched",]
    posting_status: Literal["open", "closed"]
    collected_at: date