from flask import Flask, render_template, request
import requests
from app.backend.routers.endpoints import get_driver_or_404
from app.backend.database import SessionLocal

app = Flask(__name__)
    
@app.route("/")
def home():
    db = SessionLocal()
    # try:
    #     driver = get_driver_or_404(driver_id=, db=db)
    # except requests.RequestException:
    return render_template("index.html", driver=[], error=True), 502


@app.route("/search")
def search():
    try:
        driver = get_driver_or_404()
    except requests.RequestException:
        return render_template("search.html", driver=[], error=True)
    query = request.args.get("q", "").strip()
    if query:
        driver = [g for g in driver if query.lower() in g["name"].lower()]

    return render_template("search.html")