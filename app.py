from flask import Flask, render_template_string, request

app = Flask(__name__)

HTML_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Email Auto Reply Generator</title>
    <style>
        body { font-family: Arial; background: #f4f6f8; padding: 40px; }
        .box { background: white; padding: 20px; width: 500px; margin: auto; border-radius: 8px; }
        textarea { width: 100%; height: 100px; }
        button { padding: 10px 20px; margin-top: 10px; }
        .reply { margin-top: 15px; background: #eef; padding: 10px; border-radius: 5px; }
    </style>
</head>
<body>
    <div class="box">
        <h2>AI Email Auto Reply System</h2>
        <form method="post">
            <textarea name="email" placeholder="Enter received email here..."></textarea><br>
            <button type="submit">Generate Reply</button>
        </form>

        {% if reply %}
        <div class="reply">
            <strong>Suggested Reply:</strong><br>
            {{ reply }}
        </div>
        {% endif %}
    </div>
</body>
</html>
"""

def generate_reply(email):
    email = email.lower()
    if "meeting" in email:
        return "Thank you for the update. I will attend the meeting as scheduled."
    elif "report" in email:
        return "Sure, I will share the report with you shortly."
    elif "delay" in email or "problem" in email:
        return "Sorry for the inconvenience. I am looking into the issue and will update you soon."
    elif "thank" in email:
        return "You're welcome. Happy to help!"
    else:
        return "Thank you for your email. I will get back to you soon."

@app.route("/", methods=["GET", "POST"])
def home():
    reply = ""
    if request.method == "POST":
        email = request.form["email"]
        reply = generate_reply(email)
    return render_template_string(HTML_PAGE, reply=reply)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
