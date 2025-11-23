# safe_flask_app.py
from flask import Flask, request, render_template_string, escape
import bleach

app = Flask(__name__)

# Allowed tags/attrs if you must accept limited HTML
ALLOWED_TAGS = ['b', 'i', 'u', 'em', 'strong', 'a']
ALLOWED_ATTRS = {'a': ['href', 'rel', 'target']}

# Simple page with a user message
TEMPLATE = """
<!doctype html>
<html>
  <head><meta charset="utf-8"><title>Safe Example</title></head>
  <body>
    <h1>Guest message</h1>
    <div id="message">{{ message }}</div>
    <form method="post">
      <textarea name="msg" rows="4" cols="40"></textarea><br>
      <button type="submit">Post</button>
    </form>
  </body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        raw = request.form.get("msg", "")
        # Option A: Fully escape everything (recommended)
        safe = escape(raw)
        # Option B: If you must allow limited HTML, sanitize it
        # safe = bleach.clean(raw, tags=ALLOWED_TAGS, attributes=ALLOWED_ATTRS, strip=True)
    else:
        safe = "No message yet"
    # Jinja2 auto-escapes variables by default; we pass already-safe text
    return render_template_string(TEMPLATE, message=safe)

if __name__ == "__main__":
    app.run(debug=True, port=5000)
