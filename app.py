import os

from flask import Flask, render_template, request

app = Flask(__name__)


# 首页 index
@app.route("/")
def index():
    return render_template("index.html")


@app.route("/findSomething", methods=["GET"])
def findSomething():
    str = request.args.get("str")
    flag = os.getenv("GZCTF_FLAG", "flag{asdasdadsd}")
    if str == "Lixiney_aaaaaa":
        return flag
    else:
        return "什么玩意这是，看不懂，重新提交！！"


if __name__ == "__main__":
    app.run(debug=True)
