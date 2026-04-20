from flask import Flask


def create_app(config_object: str = 'config.Config') -> Flask:
    app = Flask(__name__)
    app.config.from_object(config_object)

    from .routes import main_bp

    app.register_blueprint(main_bp)
    return app
