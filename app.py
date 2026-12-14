from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Day 2_Project Python Flask - DH52300471 - Huynh Nhat Anh Hao</h1>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)