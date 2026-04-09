from flask import Flask, render_template, request
from ollama_helper import get_arguments, parse_output

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    for_points = []
    against_points = []
    topic = ""

    if request.method == "POST":
        topic = request.form["topic"]

        raw_output = get_arguments(topic)
        for_points, against_points = parse_output(raw_output)

    return render_template(
        "index.html",
        topic=topic,
        for_points=for_points,
        against_points=against_points
    )

if __name__ == "__main__":
    app.run(debug=True)