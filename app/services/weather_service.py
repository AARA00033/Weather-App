
import requests,os
API_KEY=os.getenv("API_KEY","bc037a27374c94b2171e3b5380261c20")

def get_weather(city):
 url=f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
 d=requests.get(url).json()
 if d.get("cod")==200:
  return {"city":d["name"],"temp":d["main"]["temp"],"desc":d["weather"][0]["description"],"icon":d["weather"][0]["icon"],"lat":d["coord"]["lat"],"lon":d["coord"]["lon"]},None
 return None,d.get("message")

def get_forecast(city):
 url=f"https://api.openweathermap.org/data/2.5/forecast?q={city}&appid={API_KEY}&units=metric"
 d=requests.get(url).json()
 out=[]
 for i in d.get("list",[])[:7]:
  out.append({"temp":i["main"]["temp"],"time":i["dt_txt"],"icon":i["weather"][0]["icon"]})
 return out
