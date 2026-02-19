
def tip(w):
 if not w:return ""
 if "rain" in w["desc"]:return "Carry umbrella ☔"
 if w["temp"]>35:return "Stay hydrated 💧"
 return "Nice weather 👍"
