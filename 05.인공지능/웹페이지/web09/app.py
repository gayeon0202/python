from flask import Flask, render_template, request, send_file
from io import BytesIO
import pandas as pd
from naverapi import getNews

app = Flask(__name__, template_folder='temp', static_folder='static')

@app.route('/search')
def search():
    start=1
    display=5
    query = request.args['query']
    result = getNews(query, start, display)
    return result

@app.route('/')
def index():
    return render_template('index.html', pageName='home.html', title='감성분석')

if __name__=='__main__':
    app.run(port=5000, debug=True)