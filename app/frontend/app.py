from flask import Flask, render_template, request, redirect, url_for
import requests

app = Flask(__name__, template_folder="templates")

BACKEND_URL = "http://127.0.0.1:8000"

@app.route("/")
def home():
    try:
        response = requests.get(f"{BACKEND_URL}/drivers", timeout=5)
        response.raise_for_status()
        drivers = response.json()[:4]
    except requests.RequestException:
        drivers = []

    return render_template("index.html", drivers=drivers)


@app.route("/search")
def search():
    id = request.args.get("id", "").strip()
    driver = None
    error_message = None

    if id:
        try:
            driver_id = int(id)
            if driver_id <= 0:
                raise ValueError("Driver ID must be a positive number")
            
            response = requests.get(f"{BACKEND_URL}/drivers/{driver_id}", timeout=5)
            if response.status_code == 404:
                error_message = f"No driver found with ID {driver_id}."
            else:
                response.raise_for_status()
                driver = response.json()
        except ValueError:
            error_message = "Enter a valid driver ID"
        except requests.RequestException:
            error_message = "Backend API is down right now"
    return render_template("search.html", driver=driver, error_message=error_message)

@app.route("/create", methods=["GET", "POST"])
def create():
    error_message = None
    form_data = {
        "name": "",
        "age": "",
        "team": "", 
        "country": "",
        "image_url": ""
    }

    if request.method == "POST":
        form_data = {
            "name": request.form.get("name", "").strip(),
            "age": request.form.get("age", "").strip(),
            "team": request.form.get("team", "").strip(),
            "country": request.form.get("country", "").strip(),
            "image_url": request.form.get("image_url", "").strip(),
        }

        try:
            age_int = int(form_data["age"])
            if age_int <= 0:
                raise ValueError("Age must be greater than 0.")
            if not all([
                form_data["name"],
                form_data["team"],
                form_data["country"],
                form_data["image_url"],
            ]):
                raise ValueError("All fields are required.")

            payload = {
                "name": form_data["name"],
                "age": age_int,
                "team": form_data["team"],
                "country": form_data["country"],
                "image_url": form_data["image_url"]
            }

            response = requests.post(f"{BACKEND_URL}/drivers", json=payload, timeout=5)

            if response.status_code in (200, 201):
                return redirect(url_for("home"))
            if response.status_code == 422:
                error_message = "Validation falied, try again later"
            else:
                response.raise_for_status()
        except ValueError:
            error_message = str(ValueError)
        except requests. RequestException:
            error_message = "Unable to reach the API"

    return render_template("create.html", form_data=form_data, error=error_message)