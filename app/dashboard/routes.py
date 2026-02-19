
from flask import Blueprint,render_template
dash_bp=Blueprint("dash",__name__)

@dash_bp.route("/")
def dashboard():
 return render_template("dashboard.html")
