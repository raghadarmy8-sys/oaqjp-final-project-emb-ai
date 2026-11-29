from flask import Flask, render_template, request
from EmotionDetection.emotion_detection import emotion_detector

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/emotionDetector")
def emotion_detector_route():
    text = request.args.get("textToAnalyze")

    if not text:
        return "Invalid input. Please enter text."

    result = emotion_detector(text)

    if result is None:
        return "Invalid input. Please enter valid text."

    return (
        f"For the given text, the emotions are: "
        f"anger={result['anger']}, disgust={result['disgust']}, "
        f"fear={result['fear']}, joy={result['joy']}, "
        f"sadness={result['sadness']}. "
        f"The dominant emotion is {result['dominant_emotion']}."
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
