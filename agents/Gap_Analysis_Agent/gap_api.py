
from flask import Flask, request, jsonify
from agents.gap_analysis_agent import analyze_business

app = Flask(__name__)

@app.route("/analyze-gap", methods=["POST"])
def analyze_gap():
    try:
        data = request.get_json()

        business_profile = data.get("business_profile")
        competitor_report = data.get("competitor_report")

        if not business_profile or not competitor_report:
            return jsonify({
                "error": "Business profile and competitor report are required"
            }), 400

        result = analyze_business(
            business_profile,
            competitor_report
        )

        return jsonify({
            "message": "Gap analysis completed",
            "report": result
        }), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5002, debug=False)
