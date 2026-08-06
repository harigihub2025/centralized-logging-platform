from flask import Flask
import logging
import sys

app = Flask(__name__)

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s %(levelname)s %(message)s',
    handlers=[logging.StreamHandler(sys.stdout)]
)

@app.route('/')
def home():
    app.logger.info("Home page accessed")
    return "Centralized Logging Platform Running Successfully!"

@app.route('/error')
def error():
    try:
        x = 10 / 0
    except Exception:
        app.logger.exception("Error occurred")
        return "Error Logged Successfully"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)