from flask import Flask
import logging

app = Flask(__name__)

logging.basicConfig(
    filename='application.log',
    level=logging.INFO,
    format='%(asctime)s %(levelname)s %(message)s'
)

@app.route('/')
def home():
    logging.info("Home page accessed")
    return "Centralized Logging Platform Running Successfully!"

@app.route('/error')
def error():
    try:
        x = 10 / 0
    except Exception as e:
        logging.error(f"Error occurred: {e}")
        return "Error Logged Successfully"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
