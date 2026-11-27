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

@app.route("/update", methods=["GET", "POST"])
@app.route("/update/<int:driver_id>", methods=["GET", "POST"])
def update(driver_id=None):
    driver = None
    drivers = [] 
    error_message = None

    try:
        if driver_id is None:
            resp = requests.get(f"{BACKEND_URL}/drivers", timeout=5)
            resp.raise_for_status()
            drivers = resp.json()
        else:
            resp = requests.get(f"{BACKEND_URL}/drivers/{driver_id}", timeout=5)   
            if resp.status_code == 404:
                return render_template("update.html", driver=None, drivers=[], error_message=f"No driver found with ID {driver_id}.")
            resp.raise_for_status() 
            driver = resp.json()
    except requests.RequestException:
        return render_template("update.html", driver=None, drivers=[], error_message="Unable to reach API")

    if request.method == "POST":
        selected_id = request.form.get("driver_id")
        if driver_id is None and selected_id:
            return redirect(url_for("update", driver_id=selected_id))

        name = request.form.get("name", "").strip()
        age_raw = request.form.get("age", "").strip()
        team = request.form.get("team", "").strip()
        country = request.form.get("country", "").strip()
        image_url = request.form.get("image_url", "").strip()

        try: 
            age = int(age_raw)
            if age <= 0:
                raise ValueError("Age must be greater than 0.")

            payload = {
            "name": name, 
            "age": age,
            "team": team,
            "country": country,
            "image_url": image_url
            }

            response = requests.put(
                f"{BACKEND_URL}/drivers/{driver_id}",
                json=payload,
                timeout=5,
            )
                
            if response.status_code in (200, 204):
                return redirect(url_for("search", id=driver_id))
            if response.status_code == 404:
                error_message = f"Driver with ID {driver_id} no longer exists."
            elif response.status_code == 422:
                error_message = "Check fields."
            else:
                response.raise_for_status()

            if isinstance(driver, dict):
                driver.update(payload)
        except ValueError:
            error_message = str(ValueError)
            driver = {
                "id": driver_id,
                "name": name,
                "age": age_raw,
                "team": team,
                "country": country,
                "image_url": image_url,
            }
        except requests.RequestException:
            error_message = "Unable to update driver"

    return render_template("update.html", driver=driver, drivers=drivers, error_message=error_message)

@app.route("/delete", methods=["GET", "POST"])
def delete():
    driver = None
    drivers = []
    error_message = None

    try:
        resp = requests.get(f"{BACKEND_URL}/drivers", timeout=5)
        resp.raise_for_status()
        drivers = resp.json()
    except requests.RequestException:
        error_message = "Unable to reach API"

    if request.method == "POST":
        action = request.form.get("action")
        driver_id = request.form.get("driver_id")

        if not driver_id:
            error_message = "Please select a driver."
        else:
            if action == "select":
                try:
                    resp = requests.get(f"{BACKEND_URL}/drivers/{driver_id}", timeout=5)
                    if resp.status_code == 404:
                        error_message = f"Driver with ID {driver_id} not found."
                    else:
                        resp.raise_for_status()
                        driver = resp.json()
                except requests.RequestException:
                    error_message = "Unable to fetch driver details."

            elif action == "confirm_delete":
                try:
                    response = requests.delete(f"{BACKEND_URL}/drivers/{driver_id}", timeout=5)
                    if response.status_code in (200, 204):
                        return redirect(url_for("home"))
                    elif response.status_code == 404:
                        error_message = (f"Driver with ID {driver_id} no longer exists.")
                    else:
                        response.raise_for_status()
                except requests.RequestException:
                    error_message = ("Unable to delete driver on the backend API.")
    return render_template("delete.html", driver=driver, drivers=drivers, error_message=error_message)
