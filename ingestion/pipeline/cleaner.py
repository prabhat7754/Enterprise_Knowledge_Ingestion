import re


class TextCleaner:

    def clean(self, text):
        """
        Clean extracted document text before chunking.
        """

        if not text:
            return ""

        # Replace tabs with spaces
        text = text.replace("\t", " ")

        # Remove carriage returns
        text = text.replace("\r", "\n")

        # Remove multiple spaces
        text = re.sub(r"[ ]{2,}", " ", text)

        # Remove too many blank lines
        text = re.sub(r"\n{3,}", "\n\n", text)

        # Remove trailing spaces
        text = "\n".join(line.strip() for line in text.splitlines())

        return text.strip()