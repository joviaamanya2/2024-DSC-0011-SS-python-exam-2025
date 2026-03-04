from flask import Flask
from app.extensions import db, migrate

# Application factory function
def create_app():
    # Creating app instance
    app = Flask(__name__)
    app.config.from_object('config.Config')

    # Initializing extensions
    db.init_app(app)
    migrate.init_app(app, db)

    # Importing models
    from app.models.course_model import Course
    from app.models.program_model import Program
    from app.models.student_model import Student

    # Example route
    @app.route("/")
    def home():
        return "<h1>Welcome to the Student API</h1>"

    return app