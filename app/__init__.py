"""Flask application factory."""


def create_app():
    """Create and configure the Text Summary Generator app."""
    from flask import Flask

    from app.routes import bp

    app = Flask(__name__)
    app.config["MAX_CONTENT_LENGTH"] = 1_048_576
    app.register_blueprint(bp)
    return app
