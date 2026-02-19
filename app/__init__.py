
from flask import Flask
from .models import db
from .routes import main
from .auth.routes import auth_bp
from .dashboard.routes import dash_bp

def create_app():
 app=Flask(__name__)
 app.config["SQLALCHEMY_DATABASE_URI"]="sqlite:///app.db"
 app.config["SECRET_KEY"]="secret"
 db.init_app(app)
 app.register_blueprint(main)
 app.register_blueprint(auth_bp,url_prefix="/auth")
 app.register_blueprint(dash_bp,url_prefix="/dashboard")
 with app.app_context():
  db.create_all()
 return app
