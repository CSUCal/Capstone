from flask import Flask, render_template, request

app = Flask(__name__)

# Example data stays in memory because this beginner project does not use a database.
weekly_entries = [
    {"week": 1, "days": {day: {"calories": 0, "protein": 0, "carbs": 0, "fat": 0} for day in ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]}, "note": "Start by recording your first week."},
    {"week": 2, "days": {day: {"calories": 0, "protein": 0, "carbs": 0, "fat": 0} for day in ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]}, "note": "Keep building your routine."},
    {"week": 3, "days": {day: {"calories": 0, "protein": 0, "carbs": 0, "fat": 0} for day in ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]}, "note": "Small, consistent steps matter."},
]
days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/thanks")
def thanks():
    return render_template("thanks.html")


@app.route("/bmi", methods=["GET", "POST"])
def bmi():
    result = None
    if request.method == "POST":
        feet = float(request.form["height_feet"])
        inches = float(request.form["height_inches"])
        weight_lbs = float(request.form["weight_lbs"])
        height_inches = (feet * 12) + inches
        weight_kg = weight_lbs * 0.453592
        height_meters = height_inches * 0.0254
        bmi_value = weight_kg / (height_meters ** 2)

        if bmi_value < 18.5:
            category = "Underweight"
        elif bmi_value < 25:
            category = "Healthy range"
        elif bmi_value < 30:
            category = "Overweight"
        else:
            category = "Obesity range"

        marker = min(100, max(0, ((bmi_value - 10) / 30) * 100))
        result = {"value": round(bmi_value, 1), "category": category, "marker": round(marker, 1), "height_feet": feet, "height_inches": inches, "weight_lbs": weight_lbs}
    return render_template("bmi.html", result=result)


@app.route("/goals", methods=["GET", "POST"])
def goals():
    result = None
    profile = {"age": request.args.get("age", ""), "height_feet": request.args.get("height_feet", ""), "height_inches": request.args.get("height_inches", ""), "weight_lbs": request.args.get("weight_lbs", "")}
    if request.method == "POST":
        age = int(request.form["age"])
        feet = float(request.form["height_feet"])
        inches = float(request.form["height_inches"])
        weight_lbs = float(request.form["weight_lbs"])
        height = ((feet * 12) + inches) * 2.54
        weight = weight_lbs * 0.453592
        activity = float(request.form["activity"])
        goal = request.form["goal"]
        profile.update(request.form)
        # This estimate uses the Mifflin-St Jeor equation without a sex selection.
        maintenance = (10 * weight) + (6.25 * height) - (5 * age) + 5
        maintenance *= activity
        adjustment = 500 if goal == "lose" else -500 if goal == "gain" else 0
        target = max(1200, round(maintenance - adjustment))
        result = {
            "maintenance": round(maintenance),
            "target": target,
            "weekly_change": round(abs(adjustment) * 7 / 3500, 1),
            "protein_low": round(weight * 1.6),
            "protein_high": round(weight * 2.2),
            "goal": goal,
        }
    return render_template("goals.html", result=result, profile=profile)


@app.route("/tracker", methods=["GET", "POST"])
def tracker():
    selected_week = int(request.args.get("week", 1))
    selected_day = request.args.get("day", "Monday")
    if selected_day not in days:
        selected_day = "Monday"
    message = None
    if request.method == "POST":
        selected_week = int(request.form["week"])
        selected_day = request.form["day"]
        note = request.form.get("note", "")
        entry = next(item for item in weekly_entries if item["week"] == selected_week)
        entry["days"][selected_day].update({
            "calories": int(request.form["calories"]),
            "protein": float(request.form["protein"]),
            "carbs": float(request.form["carbs"]),
            "fat": float(request.form["fat"]),
        })
        entry.update(note=note or entry["note"])
        message = f"{selected_day} of Week {selected_week} saved. Great job keeping track!"

    current_week = next(item for item in weekly_entries if item["week"] == selected_week)
    current = current_week["days"][selected_day]
    previous_week = max(1, selected_week - 1)
    next_week = min(len(weekly_entries), selected_week + 1)
    return render_template(
        "tracker.html",
        current=current,
        selected_day=selected_day,
        days=days,
        current_note=current_week["note"],
        previous_week=previous_week,
        next_week=next_week,
        message=message,
    )


@app.route("/food", methods=["GET", "POST"])
def food():
    result = None
    if request.method == "POST":
        calories = float(request.form["calories"])
        servings = float(request.form["servings"])
        result = round(calories * servings, 1)
    return render_template("food.html", result=result)


if __name__ == "__main__":
    app.run(debug=True)
