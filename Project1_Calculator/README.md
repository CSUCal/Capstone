# Metric Mixer

Metric Mixer is a small beginner-friendly Flask website for converting measurements. The home page introduces the project, while the cooking page converts ingredient-based grams, milliliters, cups, tablespoons, and teaspoons. A separate weight page handles general weight conversions, and the navigation also includes length and temperature converters. Each converter page has dropdowns for the input and output units, a switch arrow to swap them, and a form that sends the value to Flask for calculation.

## How it works

`app.py` defines one Flask route for each page. The conversion factors are stored in Python dictionaries, so no database is needed. The cooking page uses approximate ingredient densities because grams measure weight while cups and tablespoons measure volume. When a form is submitted, Flask converts the value and renders the same page with the result or an error message. Bootstrap 5 is loaded from a CDN in the shared template.

## Run the app

1. Create and activate a virtual environment.
2. Install dependencies with `pip install -r requirements.txt`.
3. Start the development server with `python app.py`.
4. Open `http://127.0.0.1:5000` in a browser.

This was made with AI: 

I am a beginner learning Python and Flask. Build a small Flask app:
Inside the project1_calculator folder of the overall capstone folder, I would like to create a metric to imperial calculator or vice versa: an interactable arrow should switch around the unit that is being input.
I think one page should be dedicated to the different weights, with the default being a page to help cooking. It should calculate grams to oz as the first option with dropdowns for different units of measurement.
the second page should be dedicated to different units of length, once again with different dropdowns for units of measurement.
lastly i think a celsius to farenheit.
Requirements:
- app.py with app = Flask(__name__) and one route per page
- templates/base.html with a main navigation bar linking every page
  and a footer; every other page extends it with {% block content %}
- at least 3 HTML pages: index.html plus at least two more
- at least one HTML form that the app processes and responds to
- Bootstrap 5 from a CDN for styling, no other frameworks
- no database: keep data in a Python list or read it from a JSON file
- requirements.txt containing Flask and gunicorn
- end app.py with: if __name__ == "__main__": app.run(debug=True)

Show every file with its full path, and explain each file in one
or two sentences.


