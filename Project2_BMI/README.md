# A Health Tracking Tool
Live site: https://capstone-jyjk.onrender.com/

## What it does

VitalTrack is a dark-mode Flask health organizer with a BMI calculator, calorie goal planner, protein recommendations, meal recipe calculator, and weekly nutrition tracker. It is designed for people who want a simple place to estimate goals, build meals, and track daily calories, protein, carbohydrates, and fat.

## How I used AI

I used ChatGPT Codex to help build and revise the Flask app. The following are my prompts, with grammar and spelling corrected while preserving the original requests:

- I am a beginner learning Python and Flask. Build a small Flask app inside the `Project2_BMI` folder of the overall capstone folder that can assist with weight loss and weight gain. I would like the layout and appearance to be darker, like dark mode.
- The home page should have a name that you choose. Under the title, write: “A health organizer made with ChatGPT Codex for Connor A.'s Capstone Project in CIS 2020.” Add a “Get started” button that links to a BMI calculator.
- The BMI calculator should let the user enter height and weight and show where they fall on a graph. The next page should contain a calorie-deficit or calorie-surplus calculator for losing or gaining weight. For gaining muscle mass, it should also recommend protein intake based on weight.
- The last page should be a weekly chart that users can progress through, such as Week 1 and Week 2, and use to calculate how many calories they have eaten. This page could connect to another page that calculates calories per serving. All calculation pages should accept height, age, and weight.
- Requirements: use `app.py` with `app = Flask(__name__)` and one route per page; use `templates/base.html` with a main navigation bar linking every page and a footer; have every other page extend it with `{% block content %}`; include at least three HTML pages, including `index.html`; process at least one HTML form; use Bootstrap 5 from a CDN and no other frameworks; use no database; include Flask and gunicorn in `requirements.txt`; and end `app.py` with `if __name__ == "__main__": app.run(debug=True)`.
- Show every file with its full path and explain each file in one or two sentences.
- Height and weight should be entered in feet, inches, and pounds.
- When the BMI is calculated, put a button under the scale that leads to the next page. If the user clicks it, carry over the data entered for the BMI.
- Is it possible for the Food Servings Calculator to save recipes on the site for the individual using the site?
- Use browser storage to save a recipe result. Change the Food Servings page title to “Meal Calculator.” Users should be able to enter an ingredient, its macronutrients, and its calories, then click “Next” or “Finish recipe.” Ask how many servings the recipe makes, then save it. Ask for the recipe name before asking for ingredients. Saved recipes should be accessible from the Weekly Tracker so users can add servings of a meal to their day more easily.
- “Finish recipe” should add whatever ingredient is currently being entered. If there is no ingredient text, show an error message.
- On the Weekly page, add a daily option. Track carbohydrates and fats as well.
- Below Calories, Protein, Carbohydrates, and Fat, add a box that allows the user to add or subtract from that day's total.
- Use the same format as the Calories, Protein, Carbohydrates, and Fat row under the day name, but make it a row for adding or subtracting from the totals directly above it.
- When a user creates a goal, mark it on the last week accessed, or on Week 1 if no week has been accessed. When the user enters food for that day, explain whether they are over or under the goal, keeping in mind whether being over or under is helpful for their goal.
- If a user exceeds the weight-loss goal but is still below maintenance calories, let them know that they may still lose weight. On the Goal Planner page, also state how many pounds per week the goal is intended to help them lose.
- On the home page, add a small “JK” that is slightly darker than the background in the bottom-right corner. Link it to a page that says, “Thank you Justin Kennedy for the idea.”
- I deployed the app on the web, and the “JK” is not visible in the bottom-right corner.
- Add a description explaining how to use the Meal Calculator. Remove the sentence “Recipes are saved only in this browser.” Allow recipes to be downloaded and uploaded as a JSON file so users can use their data in other browsers.
- Instead of placing height and feet vertically, display “Height” followed by two boxes: one ending in `'` and the other ending in `"`.
- In the README, add my exact prompts from DELETE.txt to the “How I used AI” section, correcting grammatical issues.

The AI got the Flask routes, templates, Bootstrap layout, form processing, browser storage, calculations, and navigation mostly right. I had to review the results and request changes to the units, layout, data transfer between pages, recipe workflow, daily macro tracking, goal feedback, deployment visibility, and JSON portability. This program was the easiest to make with the AI, it felt as though every instruction I gave it, it understood. Perhaps my initial prompt was better than my other projects.

## How to run it

pip install -r requirements.txt
python app.py
