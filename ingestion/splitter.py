from langchain_text_splitters import RecursiveCharacterTextSplitter


def split_text(text):
    """
    Split extracted text into meaningful chunks.
    """

    # Remove unnecessary whitespace
    text = text.strip()

    if not text:
        return []

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        separators=[
            "\n\n",
            "\n",
            ". ",
            "? ",
            "! ",
            " ",
            ""
        ]
    )

    chunks = splitter.split_text(text)

    # Remove empty chunks
    chunks = [
        chunk.strip()
        for chunk in chunks
        if chunk.strip()
    ]

    return chunks