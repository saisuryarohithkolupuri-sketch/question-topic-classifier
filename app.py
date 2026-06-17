from flask import Flask
from flask import request
from flask import jsonify

from classifier import TopicClassifier

app = Flask(__name__)

classifier = TopicClassifier()


@app.route("/classify", methods=["POST"])
def classify_question():

    data = request.get_json()

    question = data.get("question", "")

    category = classifier.classify(question)

    return jsonify({
        "question": question,
        "category": category
    })


if __name__ == "__main__":
    app.run(debug=True)