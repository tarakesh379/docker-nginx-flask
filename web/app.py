from flask import Flask, render_template
import os

app = Flask(__name__)

@app.route("/")
def home():
    # trivial dynamic data to prove it’s not just static
    visitor = os.environ.get("VISITOR", "World")
    return render_template("index.html", name=visitor)

@app.route("/api/status")
def status():
    return {"status": "ok", "container": os.uname().nodename}
