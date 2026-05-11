from pathlib import Path
from typing import List


class DatasetLoader:
    """
    Loads and chunks technical documents for vector ingestion.
    """

    def __init__(self, file_path: str):
        self.file_path = Path(file_path)

    def load_documents(self) -> List[str]:
        """
        Load raw text paragraphs from file.
        """
        with open(self.file_path, "r", encoding="utf-8") as file:
            text = file.read()

        documents = [
            paragraph.strip()
            for paragraph in text.split("\n")
            if paragraph.strip()
        ]

        return documents

    def chunk_documents(
        self,
        documents: List[str],
        chunk_size: int = 2
    ) -> List[str]:
        """
        Combine paragraphs into semantic chunks.
        """

        chunks = []

        for i in range(0, len(documents), chunk_size):
            chunk = " ".join(documents[i:i + chunk_size])
            chunks.append(chunk)

        return chunks