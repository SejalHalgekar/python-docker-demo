
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello Sejal! My Python application is running on AWS EC2 using Docker!"

@app.route("/about")
def about():
    return "Welcome to my first Docker project!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
