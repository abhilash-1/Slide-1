from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
        <head>
            <title>Slide-1 Demo</title>
        </head>
        <body>
            <h1>Hello World!</h1>
            <h2>Containerized Python Application</h2>
            <p>Successfully deployed using GitHub Actions.</p>
        </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)