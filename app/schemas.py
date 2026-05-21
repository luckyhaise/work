from pydantic import BaseModel
from typing import List

class analyze_transcript(BaseModel):
    summary: str
    action_items = List[str]
    