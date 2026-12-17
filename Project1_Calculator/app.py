from flask import Flask, render_template, request

app = Flask(__name__)

# These lists keep the available units simple to find and easy to change.
WEIGHT_UNITS = ["grams", "kilograms", "ounces", "pounds"]
LENGTH_UNITS = ["millimeters", "centimeters", "meters", "kilometers", "inches", "feet", "yards", "miles"]
COOKING_UNITS = ["grams", "milliliters", "cups", "tablespoons", "teaspoons"]
COOKING_SYSTEMS = {
    "grams": "Metric", "milliliters": "Metric", "cups": "Imperial",
    "tablespoons": "Imperial", "teaspoons": "Imperial",
}
WEIGHT_SYSTEMS = {"grams": "Metric", "kilograms": "Metric", "ounces": "Imperial", "pounds": "Imperial"}
LENGTH_SYSTEMS = {
    "millimeters": "Metric", "centimeters": "Metric", "meters": "Metric", "kilometers": "Metric",
    "inches": "Imperial", "feet": "Imperial", "yards": "Imperial", "miles": "Imperial",
}

# Approximate grams per cup. Ingredient density changes the cup/tablespoon result.
COOKING_INGREDIENTS = {
    "water": 236.588,
    "all-purpose flour": 120,
    "granulated sugar": 200,
    "butter": 227,
    "milk": 240,
    "rice": 185,
    "pasta": 100,
    "salt": 288,
    "pepper": 96,
}

WEIGHT_TO_GRAMS = {
    "grams": 1,
    "kilograms": 1000,
    "ounces": 28.349523125,
    "pounds": 453.59237,
}

LENGTH_TO_METERS = {
    "millimeters": 0.001,
    "centimeters": 0.01,
    "meters": 1,
    "kilometers": 1000,
    "inches": 0.0254,
    "feet": 0.3048,
    "yards": 0.9144,
    "miles": 1609.344,
}


def format_result(number):
    """Return a readable answer without unnecessary zeroes."""
    return f"{number:.2f}"


def format_kitchen_fraction(number, unit):
    """Turn a volume result into a familiar approximate kitchen fraction."""
    common_fractions = [
        (0, ""), (1 / 8, "1/8"), (1 / 6, "1/6"), (1 / 4, "1/4"),
        (1 / 3, "1/3"), (3 / 8, "3/8"), (1 / 2, "1/2"),
        (5 / 8, "5/8"), (2 / 3, "2/3"), (3 / 4, "3/4"), (7 / 8, "7/8"), (1, ""),
    ]
    whole = int(number)
    fraction = number - whole
    nearest_value, nearest_text = min(common_fractions, key=lambda item: abs(item[0] - fraction))

    if nearest_value == 1:
        whole += 1
        nearest_text = ""
    if whole == 0 and nearest_text:
        approximation = nearest_text
    elif nearest_text:
        approximation = f"{whole} {nearest_text}"
    else:
        approximation = str(whole)
    return f"About {approximation} {unit}"


@app.route("/")
def index():
    return render_template("home.html")


@app.route("/cooking", methods=["GET", "POST"])
def cooking():
    result = None
    error = None
    value = request.form.get("value", "")
    ingredient = request.form.get("ingredient", "all-purpose flour")
    from_unit = request.form.get("from_unit", "grams")
    to_unit = request.form.get("to_unit", "cups")

    if request.method == "POST":
        try:
            number = float(value)
            if number < 0:
                raise ValueError
            grams_per_cup = COOKING_INGREDIENTS[ingredient]
            cooking_to_grams = {
                "grams": 1,
                "milliliters": grams_per_cup / 236.588,
                "cups": grams_per_cup,
                "tablespoons": grams_per_cup / 16,
                "teaspoons": grams_per_cup / 48,
            }
            grams = number * cooking_to_grams[from_unit]
            converted = grams / cooking_to_grams[to_unit]
            result = f"{format_result(number)} {from_unit} = {format_result(converted)} {to_unit}"
            if to_unit != "grams":
                result += f": {format_kitchen_fraction(converted, to_unit)}"
        except (ValueError, KeyError):
            error = "Please enter a non-negative number and choose valid units."

    return render_template("index.html", units=COOKING_UNITS, unit_systems=COOKING_SYSTEMS, ingredients=COOKING_INGREDIENTS,
                           ingredient=ingredient, result=result, error=error, value=value,
                           from_unit=from_unit, to_unit=to_unit)


@app.route("/weight", methods=["GET", "POST"])
def weight():
    result = None
    error = None
    value = request.form.get("value", "")
    from_unit = request.form.get("from_unit", "grams")
    to_unit = request.form.get("to_unit", "ounces")

    if request.method == "POST":
        try:
            number = float(value)
            if number < 0:
                raise ValueError
            grams = number * WEIGHT_TO_GRAMS[from_unit]
            converted = grams / WEIGHT_TO_GRAMS[to_unit]
            result = f"{format_result(number)} {from_unit} = {format_result(converted)} {to_unit}"
        except (ValueError, KeyError):
            error = "Please enter a non-negative number and choose valid units."

    return render_template("weight.html", units=WEIGHT_UNITS, unit_systems=WEIGHT_SYSTEMS, result=result, error=error,
                           value=value, from_unit=from_unit, to_unit=to_unit)


@app.route("/length", methods=["GET", "POST"])
def length():
    result = None
    error = None
    value = request.form.get("value", "")
    from_unit = request.form.get("from_unit", "meters")
    to_unit = request.form.get("to_unit", "feet")

    if request.method == "POST":
        try:
            number = float(value)
            if number < 0:
                raise ValueError
            meters = number * LENGTH_TO_METERS[from_unit]
            converted = meters / LENGTH_TO_METERS[to_unit]
            result = f"{format_result(number)} {from_unit} = {format_result(converted)} {to_unit}"
        except (ValueError, KeyError):
            error = "Please enter a non-negative number and choose valid units."

    return render_template("length.html", units=LENGTH_UNITS, unit_systems=LENGTH_SYSTEMS, result=result, error=error,
                           value=value, from_unit=from_unit, to_unit=to_unit)


@app.route("/temperature", methods=["GET", "POST"])
def temperature():
    result = None
    error = None
    value = request.form.get("value", "")
    from_unit = request.form.get("from_unit", "Celsius")
    to_unit = request.form.get("to_unit", "Fahrenheit")

    if request.method == "POST":
        try:
            number = float(value)
            if from_unit == to_unit:
                converted = number
            elif from_unit == "Celsius":
                converted = (number * 9 / 5) + 32
            else:
                converted = (number - 32) * 5 / 9
            result = f"{format_result(number)}° {from_unit} = {format_result(converted)}° {to_unit}"
        except ValueError:
            error = "Please enter a valid number and choose valid units."

    return render_template("temperature.html", result=result, error=error, value=value,
                           from_unit=from_unit, to_unit=to_unit)


if __name__ == "__main__":
    app.run(debug=True)
