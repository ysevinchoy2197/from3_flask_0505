#3-misol
from flask import Flask

app = Flask(__name__)

@app.route('/school')
def school():
    return f"Men universitetda o'qiyman"


