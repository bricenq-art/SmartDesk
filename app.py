
from flask import Flask, render_template, request, redirect, url_for

from troubleshooting import TroubleshootingEngine
from database import (
    init_db,
    create_ticket,
    get_tickets,
    update_ticket_status
)


app = Flask(__name__)
engine = TroubleshootingEngine()

init_db()


@app.route("/", methods=["GET", "POST"])
def index():
    """Display the dashboard and analyze technical issues."""

    description = ""
    result = None
    error = None

    if request.method == "POST":
        description = request.form.get("description", "").strip()

        try:
            result = engine.analyze(description)
        except ValueError as exception:
            error = str(exception)

    return render_template(
        "index.html",
        description=description,
        result=result,
        error=error
    )


@app.route("/create-ticket", methods=["POST"])
def submit_ticket():
    """Analyze an issue and create a support ticket."""

    description = request.form.get("description", "").strip()

    try:
        result = engine.analyze(description)

        solution = "\n".join(
            f"{number}. {step}"
            for number, step in enumerate(result["steps"], start=1)
        )

        create_ticket(
            description,
            result["category"],
            result["priority"],
            solution
        )

        return redirect(url_for("tickets", created=1))

    except ValueError as exception:
        return render_template(
            "index.html",
            description=description,
            result=None,
            error=str(exception)
        ), 400


@app.route("/tickets")
def tickets():
    """Display and filter support tickets."""

    search = request.args.get("search", "").strip().lower()
    status = request.args.get("status", "")

    all_tickets = get_tickets()

    filtered_tickets = [
        ticket for ticket in all_tickets
        if (
            not search
            or search in ticket["description"].lower()
            or search in ticket["category"].lower()
        )
        and (
            not status
            or ticket["status"] == status
        )
    ]

    statistics = {
        "total": len(all_tickets),
        "open": sum(
            ticket["status"] == "Open"
            for ticket in all_tickets
        ),
        "in_progress": sum(
            ticket["status"] == "In Progress"
            for ticket in all_tickets
        ),
        "resolved": sum(
            ticket["status"] == "Resolved"
            for ticket in all_tickets
        )
    }

    return render_template(
        "tickets.html",
        tickets=filtered_tickets,
        statistics=statistics,
        search=search,
        selected_status=status,
        created=request.args.get("created"),
        updated=request.args.get("updated")
    )


@app.route("/tickets/<int:ticket_id>/status", methods=["POST"])
def change_status(ticket_id):
    """Update the status of a support ticket."""

    status = request.form.get("status", "")

    try:
        updated = update_ticket_status(ticket_id, status)

        if not updated:
            return "Ticket not found.", 404

    except ValueError:
        return "Invalid ticket status.", 400

    return redirect(url_for("tickets", updated=1))


if __name__ == "__main__":
    app.run(debug=True)
