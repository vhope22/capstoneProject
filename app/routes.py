"""Page, summarize API, and health-check routes."""

from flask import Blueprint

bp = Blueprint("main", __name__)


@bp.get("/")
def index():
    """Serve the single-page interface."""
    raise NotImplementedError


@bp.get("/health")
def health():
    """Report that the process is up."""
    raise NotImplementedError


@bp.post("/api/summarize")
def summarize():
    """Validate submitted text or a .txt file and return a summary."""
    raise NotImplementedError
