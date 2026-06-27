from flask import Flask, jsonify, request, Response
from weather import REGIONS
from model import predict_risk
from ussd import handle_ussd

app = Flask(__name__)

@app.route("/")
def home():
    return "Lake Victoria Risk Prediction API"

# Browser/Mobile API endpoint
@app.route("/predict/<region>/<int:hours>")
def predict(region, hours):
    if region not in REGIONS:
        return jsonify({"error": "Invalid region"}), 400

    risk = predict_risk(region, hours)
    if risk is None:
        return jsonify({"error": "Forecast data unavailable"}), 500

    messages = {
        "LOW": "Weather appears safe for fishing.",
        "MEDIUM": "Moderate risk. Exercise caution.",
        "HIGH": "High risk conditions expected. Avoid fishing."
    }

    return jsonify({
        "region": region,
        "forecast_hours": hours,
        "risk_level": risk,
        "message": messages.get(risk, "Unknown status")
    })

# Africa's Talking USSD endpoint
@app.route("/ussd", methods=["POST"])
def ussd():
    text = request.form.get("text", "")
    response_text = handle_ussd(text)
    
    # Africa's Talking relies on a plain text content type header
    return Response(response_text, mimetype="text/plain")

if __name__ == "__main__":
    app.run(debug=True, port=5001)


    