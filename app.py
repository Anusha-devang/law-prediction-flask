from flask import Flask, render_template, request, jsonify

# Create Flask app
app = Flask(__name__)

# Home page
@app.route('/')
def home():
    return render_template('index.html')


# Prediction API
@app.route('/predict', methods=['POST'])
def predict():

    try:
        data = request.get_json()
        text = data.get("case_facts", "").lower()

        # Multiple law predictions
        if "fraud" in text or "cheating" in text:
            result = {
                "law": "IPC 420 - Fraud",
                "outcome": "Guilty"
            }

        elif "theft" in text or "steal" in text:
            result = {
                "law": "IPC 379 - Theft",
                "outcome": "Guilty"
            }

        elif "fight" in text or "attack" in text:
            result = {
                "law": "IPC 323 - Assault",
                "outcome": "Guilty"
            }

        elif "murder" in text or "kill" in text:
            result = {
                "law": "IPC 302 - Murder",
                "outcome": "Guilty"
            }

        elif "kidnap" in text:
            result = {
                "law": "IPC 363 - Kidnapping",
                "outcome": "Guilty"
            }

        else:
            result = {
                "law": "Unknown Law",
                "outcome": "Need More Evidence"
            }

        return jsonify(result)

    except Exception as e:
        return jsonify({"error": str(e)})


# Run server
if __name__ == "__main__":
    app.run(debug=True)