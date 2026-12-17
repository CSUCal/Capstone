# A Study Planner

Live site: https://project3-89u0.onrender.com/

## What it does

Study Planner is a dark-mode Flask website for organizing classes, work shifts, homework, and study sessions. Users can create recurring or one-time events, view them on a weekly planner or dated calendar, remove individual occurrences or future events, calculate the least-busy study days, select which days to use, and commit study sessions directly to the calendar.

Schedule data is saved in the browser's local storage. The navigation also includes a Download/Upload JSON File tool so users can back up their schedule or move it to another browser. The app does not use a database.

## How I used AI

I used ChatGPT Codex to help me build and revise this Flask and Python project. 

- I am a beginner learning Python and Flask. Build a small Flask app:\
  I would like the app to be in a dark mode. The home page should read "A Study Planner made with ChatGPT Codex for Connor A.'s Capstone Project in CIS 2020".  it should also read "Planning for school is the best way to ensure your workload stays managable, let's get started today!" and then a button should direct the student to the first page which would display days of the week and have options for the student to give: class schedules, work schedules, and due dates. When asking for due dates, have them give an estimated amount of time to work on each assignment. The next page should be a calendar that displays what they have going on and where, color code as necessary for work, classes, and hw. The final page, right now barebones, will calculate days that are best suited for getting work done. The idea is that it will tell them how to set aside time to get work done. Requirements: app.py with app = Flask(__name__) and one route per page; templates/base.html with a main navigation bar linking every page and a footer; every other page extends it with `{% block content %}`; at least 3 HTML pages; at least one HTML form; Bootstrap 5 from a CDN; no database; requirements.txt containing Flask and gunicorn; and end app.py with `app.run(debug=True)`.
- So I like the layout for the "Weekly planner" page moreso for thestudy planner page. I think the calendar page should actually be a calendar with a layout, weeks/dates.
- Also allow users to remove upcoming events, a vertical elipses when clicked "remove one-time event, remove all future events of this category" also when someone adds an event, let's say work or hw allow them to save it as reocurring or one-time
- Instead of a box saying "Find your best days" make a box that says "your best days are" and then make a time table for those days where they could put away a specific amount of time for studying. Homework entries ont he add schedule day should not require a start time, just an end time
- the starts ui is messed up after writing "optional for homework" perhaps someone should just select the type that they're adding to the calendar first and then the rest of the screen fills out with the required data boxes for them to input
- When choosing "Remove all future events," it should remove only future events after the one selected. and you should stay on the calendar page
- When i remove one-time event, it removes all events of that type. it hsould only remove it for the date i selected on
- STill, when i'm clicking "Remove all future events" it deletes all of that category. Let's say as an example, i click that option on december 21st, all instances of the same event from previous points of the calendar should persist.
- Now, for the study time. When someone clicks update, on the planner page, it should divide the total amount of commitment time between the best days. Then assign time to the dates of the week the user is on
- ok, it's assigning the study time, but it's not committing it. It should commit the study time to the days that are free and then add those committed times to the calendar
- great, i like the option, now one last thing. allow the user to select and deselect days on this day
- great, i like the option, now one last thing. allow the user to select and deselect days on this page. If they don't want to commit time to Thursday, let's say, they should be able to deselect it and only commit time to WEd, and Fri
- I don't think that the days are flexible. The app should be able to look at all free days, not just have preset free days. When I removed all plans from Tuesday, it is not taken into account for a best day for studying
- Great change, one last thing for this page, allow them to go through weeks
- I clicked remove all future events on the study page and it removed all events everywhere.
- Awesome, now just a question. How does data from this page get saved?
- Saving it as a json file, would that save locally to the browser?
- That's fine. I would like it to save locally to the browser, Change the default time of CIS 2020 to Thurs, 1PM to 5PM. Also on the pages tab, add a "Download/Upload JSON File" button so users may download or reupload the file that holds their data to their browsers version of the site
- Awesome. Now please remove the persistant neutral part-time job listing.
- At the bottom of the home page, please add a button that says "Professor Johal", it then leads to a hidden page with the url ending in "Thank you". it should read "Thank you so much for the class. It has been quite informative and helped me re-enjoy coding."
- If i gave you a zip file that has a .exe, would it be possible for you to get a game to run on the website or probably not since it's formatted for windows environment? I'm figuring it wouldn't but I wanted to get my Asteroids clone on the site.

The AI helped with the Flask routes, shared templates, Bootstrap layout, form processing, browser storage, JSON transfer, calendar calculations, recurring events, study-time assignments, navigation, and deletion behavior. I still had to review the results and request corrections when an event was removed too broadly, when free days were not being recognized, and when study assignments were not being committed to the calendar. This was the most frustrating to work on as I didn't have a full plan going into it, and it seemed the AI was just as confused as I was on how to implement the site. Working with it helped me understand how I wanted it to shape up.

## How to run it
pip install -r requirements.txt
python app.py

