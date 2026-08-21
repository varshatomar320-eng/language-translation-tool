from flask import Flask, request, render_template_string
import requests

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Language Translation Tool</title>
    <style>
        body {
            font-family: Arial;
            background: #f2f2f2;
            padding: 40px;
        }

        .container {
            max-width: 700px;
            margin: auto;
            background: white;
            padding: 30px;
            border-radius: 12px;
        }

        h1 {
            text-align: center;
        }

        textarea, select, button {
            width: 100%;
            padding: 12px;
            margin-top: 10px;
            margin-bottom: 15px;
            box-sizing: border-box;
        }

        button {
            background: #4CAF50;
            color: white;
            border: none;
            cursor: pointer;
        }

        .result {
            background: #eeeeee;
            padding: 15px;
            border-radius: 8px;
        }
    </style>
</head>

<body>
<div class="container">

    <h1>Language Translation Tool</h1>

    <form method="POST">

        <label>Enter Text:</label>
        <textarea name="text" rows="5" placeholder="Enter text here..." required>{{ text }}</textarea>

        <label>Source Language:</label>
        <select name="source">
            <option value="en">English</option>
            <option value="hi">Hindi</option>
            <option value="fr">French</option>
            <option value="es">Spanish</option>
            <option value="de">German</option>
        </select>

        <label>Target Language:</label>
        <select name="target">
            <option value="hi">Hindi</option>
            <option value="en">English</option>
            <option value="fr">French</option>
            <option value="es">Spanish</option>
            <option value="de">German</option>
        </select>

        <button type="submit">Translate</button>

    </form>

    {% if translation %}
    <div class="result">
        <h3>Translated Text:</h3>
        <p>{{ translation }}</p>
    </div>
    {% endif %}

</div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def translate():
    translation = ""
    text = ""

    if request.method == "POST":
        text = request.form["text"]
        source = request.form["source"]
        target = request.form["target"]

        url = "https://api.mymemory.translated.net/get"

        params = {
            "q": text,
            "langpair": f"{source}|{target}"
        }

        response = requests.get(url, params=params)
        data = response.json()

        translation = data["responseData"]["translatedText"]

    return render_template_string(
        HTML,
        translation=translation,
        text=text
    )

if __name__ == "__main__":
    app.run(debug=True)