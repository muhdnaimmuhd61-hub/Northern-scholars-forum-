
from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport"
          content="width=device-width, initial-scale=1.0">
    <title>Northern Scholars Forum</title>
    <style>
        body {
            margin: 0;
            font-family: Arial, sans-serif;
            background: #f0f5fa;
            color: #15324b;
            text-align: center;
        }
        header {
            background: #123456;
            color: white;
            padding: 35px 15px;
        }
        main {
            max-width: 650px;
            margin: 50px auto;
            padding: 30px;
            background: white;
            border-radius: 15px;
        }
        button {
            background: #1476b8;
            color: white;
            border: 0;
            padding: 13px 22px;
            border-radius: 7px;
        }
    </style>
</head>
<body>
    <header>
        <h1>NORTHERN SCHOLARS FORUM</h1>
        <p>Learn. Connect. Grow.</p>
    </header>
    <main>
        <h2>Welcome to NSF!</h2>
        <p>Connecting students with mentors and opportunities.</p>
        <button>Explore Opportunities</button>
    </main>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

if __name__ == "__main__":
    app.run(debug=True)
