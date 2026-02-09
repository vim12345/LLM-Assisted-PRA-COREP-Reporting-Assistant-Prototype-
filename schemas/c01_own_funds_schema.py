from pydantic import BaseModel
from typing import List

class Justification(BaseModel):
    rule_source: str
    rule_excerpt: str

class CorepEntry(BaseModel):
    template: str
    row: str
    column: str
    description: str
    value_gbp: float
    justification: Justification

class CorepOutput(BaseModel):
    entries: List[CorepEntry]
    assumptions: List[str]
