import calendar as calendar_module
from datetime import date, datetime, timedelta
from uuid import uuid4

from flask import Flask, jsonify, redirect, render_template, request, url_for

app = Flask(__name__)
SERVER_INSTANCE_ID = uuid4().hex
data_revision = 0

DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
EVENT_TYPES = {
    "class": "Class",
    "work": "Work",
    "homework": "Homework",
    "study": "Study time",
}
USER_EVENT_TYPES = {key: label for key, label in EVENT_TYPES.items() if key != "study"}


@app.context_processor
def inject_browser_data():
    return {
        "planner_events": events,
        "data_revision": data_revision,
        "server_instance_id": SERVER_INSTANCE_ID,
    }

# The project intentionally keeps its sample data in memory instead of using a database.
events = [
    {"id": 1, "title": "CIS 2020", "event_type": "class", "day": "Thursday", "start": "13:00", "end": "17:00", "location": "Room 204", "work_hours": 0, "event_date": "", "recurrence": "recurring"},
]


def duration_in_hours(start, end):
    """Return the length of an event, or zero when a time is not usable."""
    try:
        start_time = datetime.strptime(start, "%H:%M")
        end_time = datetime.strptime(end, "%H:%M")
        return max(0, (end_time - start_time).seconds / 3600)
    except (TypeError, ValueError):
        return 0


def event_day(event):
    """Return the weekday used by the weekly planner for an event."""
    if event.get("recurrence") == "one_time" and event.get("event_date"):
        try:
            return datetime.strptime(event["event_date"], "%Y-%m-%d").strftime("%A")
        except ValueError:
            return event["day"]
    return event["day"]


def event_is_on_date(event, calendar_date):
    """Return whether an event belongs on a particular calendar date."""
    if event.get("recurrence") == "one_time":
        return event.get("event_date") == calendar_date.isoformat()
    return (
        event.get("day") == calendar_date.strftime("%A")
        and (not event.get("recurrence_until") or calendar_date.isoformat() <= event["recurrence_until"])
        and calendar_date.isoformat() not in event.get("excluded_dates", [])
    )


def build_recommendation(available_hours, week_dates=None):
    loads = {day: 0 for day in DAYS}
    homework = []
    for event in events:
        if event.get("source") == "study_assignment":
            continue
        event_day_name = event_day(event)
        if week_dates and not event_is_on_date(event, week_dates[event_day_name]):
            continue
        if event["event_type"] == "homework":
            loads[event_day_name] += event.get("work_hours", 0)
            homework.append(event)
        else:
            loads[event_day_name] += duration_in_hours(event["start"], event["end"])

    easiest_days = sorted(DAYS, key=lambda day: loads[day])[:3]
    return {
        "available_hours": available_hours,
        "loads": loads,
        "easiest_days": easiest_days,
        "homework": sorted(homework, key=lambda item: item.get("event_date") or "9999-12-31"),
    }


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/Thank you")
def thank_you():
    return render_template("thanks.html")


@app.route("/schedule", methods=["GET", "POST"])
def schedule():
    global data_revision
    message = None
    error = None
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        event_type = request.form.get("event_type", "")
        day = request.form.get("day", "")
        start = request.form.get("start", "")
        end = request.form.get("end", "")
        location = request.form.get("location", "").strip()
        event_date = request.form.get("event_date", "")
        recurrence = request.form.get("recurrence", "")
        work_hours = request.form.get("work_hours", "0") or "0"

        try:
            work_hours = float(work_hours)
            if not title or event_type not in EVENT_TYPES or day not in DAYS or not end or work_hours < 0:
                raise ValueError
            if event_type != "homework" and not start:
                raise ValueError
            if recurrence not in {"recurring", "one_time"}:
                raise ValueError
            if recurrence == "one_time" and not event_date:
                raise ValueError
            if duration_in_hours(start, end) <= 0:
                raise ValueError
            events.append({
                "id": max((event["id"] for event in events), default=0) + 1,
                "title": title,
                "event_type": event_type,
                "day": day,
                "start": start,
                "end": end,
                "location": location,
                "work_hours": work_hours if event_type == "homework" else 0,
                "event_date": event_date if recurrence == "one_time" else "",
                "recurrence": recurrence,
            })
            data_revision += 1
            message = f"{EVENT_TYPES[event_type]} added to your study planner."
        except ValueError:
            error = "Please complete the required fields and use valid times and hours."
    return render_template("schedule.html", days=DAYS, event_types=USER_EVENT_TYPES, message=message, error=error)


@app.route("/remove-event", methods=["POST"])
def remove_event():
    global data_revision
    try:
        event_id = int(request.form["event_id"])
    except (KeyError, ValueError):
        return render_template("schedule.html", days=DAYS, event_types=USER_EVENT_TYPES, error="That event could not be found.")

    target = next((event for event in events if event["id"] == event_id), None)
    if not target:
        return render_template("schedule.html", days=DAYS, event_types=USER_EVENT_TYPES, error="That event could not be found.")

    action = request.form.get("action", "one")
    if action == "category":
        cutoff = target.get("event_date")
        if target.get("recurrence") == "one_time" and cutoff:
            # Keep the selected event and everything before it. Remove only later events.
            events[:] = [event for event in events if not (
                event["event_type"] == target["event_type"]
                and event.get("recurrence") == "one_time"
                and event.get("event_date", "") > cutoff
            )]
        elif target.get("recurrence") == "recurring" and request.form.get("occurrence_date"):
            # Keep the selected occurrence and all earlier occurrences in the series.
            target["recurrence_until"] = request.form["occurrence_date"]
        else:
            # A recurring item removed without a calendar date ends the whole series.
            events[:] = [event for event in events if event["id"] != event_id]
        message = f"Later {EVENT_TYPES[target['event_type']].lower()} events were removed."
    else:
        occurrence_date = request.form.get("occurrence_date")
        if target.get("recurrence") == "recurring" and occurrence_date:
            target.setdefault("excluded_dates", []).append(occurrence_date)
        else:
            events[:] = [event for event in events if event["id"] != event_id]
        message = f"{target['title']} was removed."
    data_revision += 1
    if request.form.get("return_to") == "calendar":
        return redirect(url_for("calendar", year=request.form.get("year"), month=request.form.get("month")))
    if request.form.get("return_to") == "planner":
        return redirect(url_for("planner", week_start=request.form.get("week_start")))
    return render_template("schedule.html", days=DAYS, event_types=USER_EVENT_TYPES, message=message)


@app.route("/data", methods=["GET", "POST"])
def data():
    global data_revision
    if request.method == "POST":
        uploaded_events = request.get_json(silent=True)
        if not isinstance(uploaded_events, list):
            return jsonify({"error": "The uploaded data must be a JSON list."}), 400
        if any(not isinstance(event, dict) or "id" not in event for event in uploaded_events):
            return jsonify({"error": "Each event must be a JSON object with an id."}), 400
        events[:] = uploaded_events
        data_revision += 1
    return jsonify(events)


@app.route("/calendar")
def calendar():
    today = date.today()
    try:
        year = int(request.args.get("year", today.year))
        month = int(request.args.get("month", today.month))
        if month < 1 or month > 12:
            raise ValueError
    except ValueError:
        year, month = today.year, today.month

    month_grid = []
    for week in calendar_module.monthcalendar(year, month):
        row = []
        for day_number in week:
            day_events = []
            if day_number:
                calendar_date = date(year, month, day_number)
                day_name = calendar_date.strftime("%A")
                for event in events:
                    recurring = (
                        event.get("recurrence") == "recurring"
                        and event["day"] == day_name
                        and (not event.get("recurrence_until") or calendar_date.isoformat() <= event["recurrence_until"])
                        and calendar_date.isoformat() not in event.get("excluded_dates", [])
                    )
                    one_time = event.get("recurrence") == "one_time" and event.get("event_date") == calendar_date.isoformat()
                    if recurring or one_time:
                        day_events.append(event)
            row.append({"number": day_number, "date": calendar_date.isoformat() if day_number else "", "events": day_events})
        month_grid.append(row)

    previous = date(year, month, 1).replace(day=1)
    if month == 1:
        previous = date(year - 1, 12, 1)
    else:
        previous = date(year, month - 1, 1)
    if month == 12:
        following = date(year + 1, 1, 1)
    else:
        following = date(year, month + 1, 1)
    return render_template("calendar.html", month_grid=month_grid, month_name=calendar_module.month_name[month], month_number=month, year=year,
                           previous=previous, following=following, today=today)


@app.route("/planner", methods=["GET", "POST"])
def planner():
    global data_revision
    available_hours = 2
    today = date.today()
    try:
        requested_week = datetime.strptime(request.values.get("week_start", ""), "%Y-%m-%d").date()
        week_start = requested_week - timedelta(days=requested_week.weekday())
    except ValueError:
        week_start = today - timedelta(days=today.weekday())
    week_dates = {day: week_start + timedelta(days=index) for index, day in enumerate(DAYS)}
    if request.method == "POST":
        # Updating replaces only the study blocks generated for this displayed week.
        week_date_values = {calendar_date.isoformat() for calendar_date in week_dates.values()}
        events[:] = [event for event in events if not (
            event.get("source") == "study_assignment"
            and event.get("event_date") in week_date_values
        )]
        data_revision += 1
        try:
            available_hours = max(0.5, float(request.form.get("available_hours", 2) or 2))
        except ValueError:
            available_hours = 2
    recommendations = build_recommendation(available_hours, week_dates)
    if request.method == "POST":
        selected_days = [day for day in DAYS if day in request.form.getlist("study_days")]
    else:
        selected_days = recommendations["easiest_days"][:]
    if not selected_days:
        selected_days = recommendations["easiest_days"][:1]
    recommendations["selected_days"] = selected_days
    per_day = round(available_hours / len(selected_days), 1)
    recommendations["assignments"] = [
        {"day": day, "date": week_dates[day], "hours": per_day}
        for day in selected_days
    ]
    if request.method == "POST":
        for assignment in recommendations["assignments"]:
            events.append({
                "id": max((event["id"] for event in events), default=0) + 1,
                "title": f"Study session · {assignment['hours']} hours",
                "event_type": "study",
                "day": assignment["day"],
                "start": "18:00",
                "end": "23:59",
                "location": "",
                "work_hours": 0,
                "study_hours": assignment["hours"],
                "event_date": assignment["date"].isoformat(),
                "recurrence": "one_time",
                "source": "study_assignment",
            })
        data_revision += 1
    weekly_events = {day: [event for event in events if event_is_on_date(event, week_dates[day])] for day in DAYS}
    return render_template("planner.html", recommendations=recommendations, days=DAYS, weekly_events=weekly_events,
                           week_dates=week_dates, week_start=week_start,
                           previous_week=week_start - timedelta(days=7), next_week=week_start + timedelta(days=7))


if __name__ == "__main__":
    app.run(debug=True)
