from abc import ABC, abstractmethod
from pathlib import Path
from typing import List
from concurrent.futures import Future

from src.sources.uspto.models.patent_doc import PatentDoc

class PatentRepository(ABC):

    @abstractmethod
    def search_patents(self, query_text: str) -> Future[List[PatentDoc]]:
        pass

    @abstractmethod
    def download_pdf(self, document_id: str, output_dir: Path) -> Future[None]:
        pass
