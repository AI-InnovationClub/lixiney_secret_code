from flask import Flask
from flask import request
from flask import render_template

app = Flask(__name__)

#首页 index
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/findSomething',methods=['GET'])
def findSomething():
    str = request.args.get('str')
    flag = "flag{asdasdadsd}"
    if(str == 'Lixiney_aaaaaa'):
        return flag
    else:
        return "什么玩意这是，看不懂，重新提交！！"
    
if __name__ == '__main__':
    app.run(debug=True)