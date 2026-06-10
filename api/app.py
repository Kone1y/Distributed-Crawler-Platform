import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from flask import Flask, current_app
from flask_cors import CORS


def create_app(testing: bool = False) -> Flask:
    app = Flask(__name__)
    app.config["TESTING"] = testing
    CORS(app)

    from api.routes.articles import articles_bp
    from api.routes.products import products_bp
    from api.routes.stats import stats_bp
    from api.routes.tasks import tasks_bp

    app.register_blueprint(articles_bp)
    app.register_blueprint(products_bp)
    app.register_blueprint(stats_bp)
    app.register_blueprint(tasks_bp)

    if not testing:
        from pipeline.storage import SessionLocal
        app.extensions["db"] = SessionLocal()

    return app


if __name__ == "__main__":
    from config.settings import FLASK_CONFIG

    app = create_app()
    app.run(
        host=FLASK_CONFIG["host"],
        port=FLASK_CONFIG["port"],
        debug=FLASK_CONFIG["debug"],
    )
