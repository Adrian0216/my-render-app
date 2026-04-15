from flask import Flask
import os

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello, Render! This is my first app."

if __name__ == "__main__":
    # Render provides a PORT environment variable automatically
    port = int(os.environ.get("PORT", 5000))
    # Bind to 0.0.0.0 so it's accessible externally
    app.run(host="0.0.0.0", port=port)
