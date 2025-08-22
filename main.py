from flask import Flask
from datetime import datetime

app = Flask(__name__)


@app.route("/bmi/height=<h>&weight=<w>")
def get_bmi(h, w):
    bmi = round(eval(w) / (eval(h) / 100) ** 2, 2)

    return f"身高:{h} 體重:{w}BMI:{bmi}"


@app.route("/books/<int:id>")
def get_books(id=None):
    try:
        books = {1: "python", 2: "java", 3: "flask"}

        if id == None:
            return books

        return books[id]
    except Exception as e:
        return f"書籍編號錯誤:{e}"


@app.route("/nowtime")
def now_time():
    time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(time)

    return time


app.run(debug=True)
