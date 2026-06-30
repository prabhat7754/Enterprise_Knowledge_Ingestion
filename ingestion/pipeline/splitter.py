from langchain_text_splitters import RecursiveCharacterTextSplitter


class SmartSplitter:

    def __init__(self):

        self.splitter = RecursiveCharacterTextSplitter(

            chunk_size=1000,

            chunk_overlap=200,

            length_function=len,

            separators=[
                "\n\n",
                "\n",
                ". ",
                "? ",
                "! ",
                ": ",
                "; ",
                ", ",
                " ",
                ""
            ]

        )

    def split(self, text):

        if not text:
            return []

        chunks = self.splitter.split_text(text)

        clean_chunks = []

        for chunk in chunks:

            chunk = chunk.strip()

            if len(chunk) > 20:

                clean_chunks.append(chunk)

        return clean_chunks