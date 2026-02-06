"""Quart web application factory."""

from quart import Quart

from .routes import counter_bp


def create_app() -> Quart:
    """Create and configure the Quart application.
    
    This factory pattern allows for easy testing and expansion.
    Add new blueprints here as the application grows.
    """
    app = Quart(__name__)
    
    # Register blueprints
    app.register_blueprint(counter_bp)
    
    # Add more blueprints here as needed:
    # app.register_blueprint(other_bp, url_prefix="/other")
    
    return app


# Default app instance for convenience
app = create_app()
