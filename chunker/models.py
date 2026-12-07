from dataclasses import dataclass
from typing import overload


@dataclass(frozen=True)
class Chunk:
    """
    A Chunk in the document.
    """

    text: str
    index: int
    source: str


class Document:
    """
    Document hold a list of chunks and its source. It is used to represent 
    a document that has been split into chunks, along with the source from 
    which it was extracted.
    """

    def __init__(self, chunks: list[Chunk], source: str):
        self.chunks = list(chunks)
        self.source = source

    def __len__(self) -> int:
        return len(self.chunks)

    @overload
    def __getitem__(self, index: int) -> Chunk:
        ...

    @overload
    def __getitem__(self, index: slice) -> list[Chunk]:
        ...

    def __getitem__(self, index: int | slice) -> Chunk | list[Chunk]:
        return self.chunks[index]

    def __repr__(self) -> str:
        return f"Document(source={self.source!r}, chunks={len(self.chunks)})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Document):
            return NotImplemented
        return self.source == other.source and self.chunks == other.chunks
