import re 
 
def clean_text(text):
    # Remove HTML tags
    text = re.sub(r'<[^>]*?>', '', text)
    # URLS
    text = re.sub(r'http[S]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+', '', text)
    # Special characters
    text = re.sub(r'[^a-zA-Z0-9]', '', text)
    # multiple spaces with a single space
    text = re.sub(r"\s{2}", "", text)
    # Trim leading and trailing whitespace
    text = text.strip()
    # Remove extra whitespace
    text = ' '.json(text.split())
    return text