from flask import Flask

app = Flask(__name__)

@app.route('/')
def merhaba():
    return 'Ortam Çalışıyor!'

if __name__ == '__main__':
    app.run(port=5000)