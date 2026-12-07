from chunker.models import Chunk, Document


def test_chunk_length() -> None:
    chunk1 = Chunk("This is the first chunk.", 0, "source1.txt")
    chunk2 = Chunk("This is the second chunk.", 1, "source1.txt")
    document = Document([chunk1, chunk2], "source1.txt")

    assert len(document) == 2
    assert document[0] == chunk1
    assert document[1] == chunk2
    assert document[0:1] == [chunk1]


def test_document_equality() -> None:
    chunk1 = Chunk("This is the first chunk.", 0, "source1.txt")
    chunk2 = Chunk("This is the second chunk.", 1, "source1.txt")
    
    chunk3 = Chunk("This is the first chunk.", 0, "source1.txt")
    chunk4 = Chunk("This is the second chunk.", 1, "source1.txt")
    
    document1 = Document([chunk1, chunk2], "source1.txt")
    document2 = Document([chunk3, chunk4], "source1.txt")

    assert document1 == document2

    document3 = Document([chunk1], "source1.txt")
    assert document1 != document3
    
def test_document_chunk_equality() -> None:
    chunk1 = Chunk("This is the first chunk.", 0, "source1.txt")
    chunk2 = Chunk("This is the second chunk.", 1, "source1.txt")
    document1 = Document([chunk1, chunk2], "source1.txt")
    
    assert document1[0].text == "This is the first chunk."


def test_document_inequality() -> None:
    chunk1 = Chunk("This is the first chunk.", 0, "source1.txt")
    chunk2 = Chunk("This is the second chunk.", 1, "source1.txt")
    document1 = Document([chunk1, chunk2], "source1.txt")

    chunk3 = Chunk("This is a different chunk.", 0, "source2.txt")
    document2 = Document([chunk3], "source2.txt")

    assert document1 != document2


def test_document_reverse() -> None:
    chunk1 = Chunk("This is the first chunk.", 0, "source1.txt")
    chunk2 = Chunk("This is the second chunk.", 1, "source1.txt")
    document = Document([chunk1, chunk2], "source1.txt")

    assert repr(document) == "Document(source='source1.txt', chunks=2)"
