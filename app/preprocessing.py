import re

# Common English stop words
stop_words = {
    "a", "an", "the", "is", "are", "am", "was", "were",
    "and", "or", "but", "of", "to", "in", "on", "for",
    "with", "at", "by", "from", "this", "that", "it",
    "i", "you", "he", "she", "they", "we", "my", "your"
}

def clean_text(text):
    text = str(text)
    text = text.lower()

    # Remove special characters
    text = re.sub(r"[^a-zA-Z\s]", "", text)

    # Remove stop words
    words = text.split()
    words = [word for word in words if word not in stop_words]

    return " ".join(words)