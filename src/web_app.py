# from flask import Flask, render_template, request
# import pickle
# import pandas as pd

# app = Flask(__name__, template_folder="../templates")

# # Load trained model
# model = pickle.load(open("models/house_price_model.pkl", "rb"))

# @app.route("/", methods=["GET", "POST"])
# def index():
#     prediction = None

#     if request.method == "POST":
#         data = {
#             "Area": float(request.form["Area"]),
#             "Bedrooms": int(request.form["Bedrooms"]),
#             "Bathrooms": int(request.form["Bathrooms"]),
#             "Age": int(request.form["Age"]),
#             "Location": request.form["Location"],
#             "Property_Type": request.form["Property_Type"]
#         }

#         df = pd.DataFrame([data])
#         pred = model.predict(df)[0]
#         prediction = f"₹ {pred:,.0f}"

#     return render_template("index.html", prediction=prediction)

# if __name__ == "__main__":
#     app.run(debug=True)


from flask import Flask, render_template, request
import pickle
import pandas as pd
import os

app = Flask(__name__, template_folder="../templates")

# ---------- Paths ----------
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "models", "house_price_model.pkl")
DATA_PATH = os.path.join(BASE_DIR, "data", "house_prices.csv")

# ---------- Load model ----------
with open(MODEL_PATH, "rb") as f:
    model = pickle.load(f)

# ---------- Load dataset for dropdown values ----------
df_data = pd.read_csv(DATA_PATH)
LOCATIONS = sorted(df_data["Location"].unique())
PROPERTY_TYPES = sorted(df_data["Property_Type"].unique())


@app.route("/", methods=["GET", "POST"])
def index():
    prediction = None

    if request.method == "POST":
        # ----- Safe numeric parsing -----
        try:
            area = float(request.form["Area"])
            bedrooms = int(request.form["Bedrooms"])
            bathrooms = int(request.form["Bathrooms"])
            age = int(request.form["Age"])
        except:
            return render_template(
                "index.html",
                prediction="Invalid numeric input",
                locations=LOCATIONS,
                property_types=PROPERTY_TYPES
            )

        # ----- Build input row -----
        input_data = {
            "Area": area,
            "Bedrooms": bedrooms,
            "Bathrooms": bathrooms,
            "Age": age,
            "Location": request.form["Location"],
            "Property_Type": request.form["Property_Type"]
        }

        df_input = pd.DataFrame([input_data])

        # ----- Predict -----
        pred = model.predict(df_input)[0]
        prediction = f"₹ {pred:,.0f}"

    return render_template(
        "index.html",
        prediction=prediction,
        locations=LOCATIONS,
        property_types=PROPERTY_TYPES
    )


if __name__ == "__main__":
    app.run(debug=True)