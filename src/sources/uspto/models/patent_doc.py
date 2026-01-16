from dataclasses import dataclass
from typing import Optional

@dataclass
class PatentDoc:
    document_id: Optional[str] = None
    invention_title: Optional[str] = None
