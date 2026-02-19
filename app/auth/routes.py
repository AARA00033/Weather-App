
from flask import Blueprint,render_template,request,redirect,url_for,session
from ..models import db,User

auth_bp=Blueprint("auth",__name__)

@auth_bp.route("/login",methods=["GET","POST"])
def login():
 if request.method=="POST":
  email=request.form["email"]
  password=request.form["password"]
  u=User.query.filter_by(email=email).first()
  if u and u.password==password:
   session["user"]=email
   return redirect(url_for("main.index"))
 return render_template("login.html")

@auth_bp.route("/register",methods=["GET","POST"])
def register():
 if request.method=="POST":
  email=request.form["email"]
  password=request.form["password"]
  if not User.query.filter_by(email=email).first():
   db.session.add(User(email=email,password=password))
   db.session.commit()
   return redirect(url_for("auth.login"))
 return render_template("register.html")

@auth_bp.route("/logout")
def logout():
 session.clear()
 return redirect(url_for("auth.login"))
