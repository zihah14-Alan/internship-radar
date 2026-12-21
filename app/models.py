from datetime import date
from typing import Literal

from pydantic import BaseModel, HttpUrl

AuthStatus = Literal["yes", "no", "not_stated", "not_fetched", "conflict"]

class Posting(BaseModel):
    company: str
    title: str
    url: HttpUrl
    grad_window_quote: str | None
    includes_2027_12: Literal["yes", "no", "unknown"]
    auth_quote: str | None
    accepts_pre_opt: AuthStatus
    accepts_cpt: AuthStatus
    offers_sponsorship: AuthStatus
    posting_status: Literal["open", "closed"]
    collected_at: date