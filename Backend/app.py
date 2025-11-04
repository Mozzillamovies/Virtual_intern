from flask import Flask, request, jsonify
from flask_cors import CORS
from utils.task_recommend import recommend_role  # your AI function

app = Flask(__name__)
CORS(app)  # allow frontend access

@app.route('/api/quiz', methods=['POST'])
def quiz():
    data = request.get_json()
    interests = data.get('interests', [])
    answers = data.get('answers', {})

    # Combine all text responses into one input string
    combined_text = " ".join(interests) + " " + " ".join(answers.values())

    # Use AI recommender
    predicted_field = recommend_role(combined_text)

    return jsonify({
        "status": "success",
        "predicted_field": predicted_field,
        "message": f"User fits best in {predicted_field}"
    })



if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
