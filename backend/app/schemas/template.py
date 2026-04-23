from pydantic import BaseModel
from typing import Optional

class TemplateCreate(BaseModel):
    name: str
    category: str
    prompt_text: str
    variables: Optional[dict] = None
