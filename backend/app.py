from flask import Flask
from flask_cors import CORS
from dotenv import load_dotenv

from routes.order import order_bp

load_dotenv()

app = Flask(__name__)
CORS(app)

# Register blueprints
app.register_blueprint(order_bp, url_prefix="/api")

@app.route("/", methods=["GET"])
def health_check():
    return {
        "status": "OK",
        "message": "Hotel QR Backend is running 🚀"
    }

if __name__ == "__main__":
    app.run(debug=True)
