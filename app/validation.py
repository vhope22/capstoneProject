"""Input checks for extension, size, encoding, and length."""

MAX_BYTES = 1_048_576
MIN_CHARS = 20


def validate_upload(filename, raw):
    """Validate a single uploaded file. Return normalized text or raise ValueError."""
    raise NotImplementedError


def validate_text(text):
    """Validate pasted text. Return normalized text or raise ValueError."""
    raise NotImplementedError
