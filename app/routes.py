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
    text = request.form.get("text, "")
    summary = ""
    if request.method == "POST":
        result = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "You are a helpful assistant that summarizes text."},
                {"role": "user", "content": text}
            ]
        )
        summary = result.choices[0].message.content

    return render_template("index.html", summary=summary)

if __name__ == "__main__":
    app.run(debug=True)