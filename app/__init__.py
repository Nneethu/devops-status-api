from flask import Flask
from prometheus_flask_exporter import PrometheusMetrics
from prometheus_client import Counter

REQUEST_COUNT = Counter(
    "http_requests",
    "Total number of HTTP requests"
)


def create_app():
    app = Flask(__name__)

    PrometheusMetrics(app)

    @app.before_request
    def count_requests():
        REQUEST_COUNT.inc()

    from app.main import main
    app.register_blueprint(main)

    return app
