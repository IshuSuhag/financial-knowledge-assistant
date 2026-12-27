
import re


def clean_text(text):

    # Replace tabs with spaces
    text = text.replace("\t", " ")

    # Replace multiple spaces with a single space
    text = re.sub(r" {2,}", " ", text)

    # Remove spaces at the beginning and end of lines
    text = "\n".join(line.strip() for line in text.splitlines())

    # Replace three or more consecutive newlines with two
    text = re.sub(r"\n{3,}", "\n\n", text)

    # Remove leading and trailing whitespace
    text = text.strip()

    return text
