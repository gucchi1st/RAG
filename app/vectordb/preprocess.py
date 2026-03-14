import re


def clean_text(docs):

    cleaned_docs = []

    for doc in docs:

        text = doc.page_content

        text = re.sub(r'\n+', '\n', text)
        text = re.sub(r'\s+', ' ', text)
        text = re.sub(r'(Page|Trang)\s*\d+', '', text)

        doc.page_content = text.strip()

        cleaned_docs.append(doc)

    return cleaned_docs