from datetime import datetime
from flask import Flask
from flask import render_template

app = Flask(__name__)

news_items = {
    1: {'id': 1, 'title': 'First news', 'body': 'This is the first news.'},
    2: {'id': 2, 'title': 'Second news', 'body': 'This is the second news.'},
    3: {'id': 3, 'title': 'Third news', 'body': 'This is the third news.'},
}

@app.route('/')
def index():
    return render_template('index.html', name='Krittaporn',
                           time=datetime.now(),
                           news_items=news_items.values())

@app.route('/news/<int:id>/')
def show_news_item(id):
    item = news_items[id]
    return render_template('news_item.html',
                           title=item['title'], body=item['body'])