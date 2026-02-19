
from flask import Blueprint,render_template,request,session,redirect,url_for
from .services.weather_service import get_weather,get_forecast
from .services.ai_service import tip

main=Blueprint("main",__name__)

@main.route("/",methods=["GET","POST"])
def index():
 if "user" not in session:
  return redirect(url_for("auth.login"))

 weather=None
 forecast=[]
 advice=None

 if request.method=="POST":
  city=request.form["city"]
  weather,_=get_weather(city)
  forecast=get_forecast(city)
  advice=tip(weather)

 return render_template("index.html",weather=weather,forecast=forecast,advice=advice,user=session.get("user"))
