# Unit Converter
"Live site: https://capstone-gapy.onrender.com/"

## What it does

This is a dark-mode Flask unit converter with separate cooking, weight, length, and temperature tools. It is designed for cooks adapting metric recipes to imperial measurements, students practicing unit conversions, and anyone who needs quick everyday measurement estimates.

## How I used AI

I used ChatGPT Codex to help build and revise the Flask app. My prompts included:

- I am a beginner learning Python and Flask. Build a small Flask app:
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
  Show every file with its full path, and explain each file in one or two sentences.
  Please make a README.md file that explains what the app does and how it works. below that, clarify that this was made with ai and after a colon, put the above prompt in the README

- I think on the Cooking and Weight page, there should be one that is purely for weight. and one that's for cooking. Converting grams to cups, or tablespoons. I think there should be a disclaimer as subtext about grams being about weight and the cups/tablespoons being about volume and that these are estimates meant to help cooks using a metric recipe in an imperial household

- I think that it should round the nearest hundredths place

- Please add milk to cooking sheet, rice, pasta, salt, pepper, and a generalized "herb" for the ingredient list

- On the cooking one. after the conversion, you should have it say eg. "2222.00 grams = 18.52 cups: About 18 1/2 cups" it should be explained in fractions as imperial units of measurement tend to have fractional measurements like 1/3 1/4 1/2

- Add teaspoons as well for the cooking converter

- Where it says "From" and "To" i want the dropdowns to be "From: Metric" and "To: Imperial" and the text should swap when the drop downs are swapped. This goes for all pages except for temperature. The respected units should be under those dropdowns. For liquids there should be milliliters on the cooking page

- The drop downs still have units of measurement from the other system's units. it should be exclusively metric or imperial

- Can we include a dark mode option at the bottom of the page?

- lastly, please make the default mode dark mode

- can there be a home page when clicked instead of going to the cooking page, it has text that reads. "A unit converter made with ChatGPT Codex for Connor A.'s Capstone Project in CIS 2020"

The AI got the Flask routes, shared templates, Bootstrap layout, form processing, conversion calculations, navigation, dark mode, and unit-switching behavior mostly right. I had to review the results and request changes to separate cooking from weight, add ingredient-based cooking estimates, add fractional kitchen approximations, restrict dropdowns to metric or imperial units, add milliliters, set dark mode as the default, and create the home page. It usually understood what I wanted, but it often accomplished it in the least useful way the first time. As shown in my prompts, I could usually be vague and expect a helpful answer, but I still had to request specific adjustments to the app.

The following is my exact initial prompt:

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

Please make a README.md file that explains what the app does and how it works. below that, clarify that this was made with ai and after a colon, put the above prompt in the README

## How to run it

"pip install -r requirements.txt
python app.py"
