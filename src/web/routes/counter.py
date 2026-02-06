"""Counter routes blueprint."""

from quart import Blueprint, redirect, url_for, render_template

from ...counter import counter

bp = Blueprint("counter", __name__)


@bp.route("/")
async def index():
    """Render the counter page."""
    return await render_template("index.html", count=counter.value)


@bp.route("/increment", methods=["POST"])
async def increment():
    """Increment counter and redirect to index."""
    counter.increment()
    return redirect(url_for("counter.index"))


@bp.route("/decrement", methods=["POST"])
async def decrement():
    """Decrement counter and redirect to index."""
    counter.decrement()
    return redirect(url_for("counter.index"))


@bp.route("/reset", methods=["POST"])
async def reset():
    """Reset counter and redirect to index."""
    counter.reset()
    return redirect(url_for("counter.index"))


@bp.route("/api/count")
async def api_count():
    """API endpoint to get current count as JSON."""
    return {"count": counter.value}
