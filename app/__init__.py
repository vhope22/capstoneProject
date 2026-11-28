"""Flask application factory."""


def create_app():
    """Create and configure the Text Summary Generator app."""
    import os
    from flask import Flask
    from dotenv import load_dotenv
    from groq import Groq

    load_dotenv()
    client = Groq(
        api_key=os.environ.get("GROQ_API_KEY"),
    )
    app.config["GROQ_CLIENT"] = client

    from app.routes import bp

    app = Flask(__name__)
    app.config["MAX_CONTENT_LENGTH"] = 1_048_576
    app.register_blueprint(bp)
    return app
