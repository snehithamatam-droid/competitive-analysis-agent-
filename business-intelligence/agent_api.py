
from flask import Flask, request, jsonify
from agents.competitor_agent import run_competitor_research

app = Flask(__name__)


@app.route("/analyze", methods=["POST"])
def analyze():
    try:
        data = request.get_json(silent=True) or {}

        business_name = data.get("business_name")
        location = data.get("location")

        if not business_name or not location:
            return jsonify({
                "error": "Business name and location are required"
            }), 400

        report = run_competitor_research(
            business_name,
            location
        )

        return jsonify({
            "message": "Competitor research completed",
            "report": report
        }), 200

    except Exception as e:
        print("Agent error:", str(e))
        return jsonify({
            "error": str(e)
        }), 500


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001, debug=False)
