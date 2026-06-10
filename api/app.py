from flask import Flask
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

    return app
