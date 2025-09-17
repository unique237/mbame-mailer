from flask import Flask

app = Flask(__name__)

@app.route('/')
def index():
    return "Welcome to the Mailer Service!"

@app.route('/james')
def james():
    return "Hello, James!"

@app.route('/ping')
def ping():
    return {"status": "ok" }

if __name__ == '__main__':
    app.run(debug=True)