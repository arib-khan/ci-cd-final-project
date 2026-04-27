"""
Routes module — defines all API endpoints for the counter microservice.
Each endpoint handles a specific HTTP method and path.
"""
from flask import jsonify, url_for, abort
from service import app
from service.common import status

# In-memory store for all counters
_counter_store = {}


# ------------------------------------------------------------------
# Health check
# ------------------------------------------------------------------
@app.route("/health")
def health():
    """Returns service health status"""
    return jsonify(dict(status="OK")), status.HTTP_200_OK


# ------------------------------------------------------------------
# Root / index
# ------------------------------------------------------------------
@app.route("/")
def index():
    """Root endpoint — returns basic service info"""
    app.logger.info("Base URL was requested")
    return jsonify(
        status=status.HTTP_200_OK,
        message="Hit Counter Service",
        version="1.0.0",
        url=url_for("list_counters", _external=True),
    )


# ------------------------------------------------------------------
# List all counters
# ------------------------------------------------------------------
@app.route("/counters", methods=["GET"])
def list_counters():
    """Returns a list of all existing counters"""
    app.logger.info("Listing all available counters")
    result = [
        dict(name=k, counter=v) for k, v in _counter_store.items()
    ]
    return jsonify(result)


# ------------------------------------------------------------------
# Create a counter
# ------------------------------------------------------------------
@app.route("/counters/<name>", methods=["POST"])
def create_counters(name):
    """Creates a new counter with the given name, starting at zero"""
    app.logger.info("Creating counter: %s", name)

    if name in _counter_store:
        return abort(
            status.HTTP_409_CONFLICT,
            f"Counter '{name}' already exists"
        )

    _counter_store[name] = 0
    location_url = url_for("read_counters", name=name, _external=True)

    return (
        jsonify(name=name, counter=0),
        status.HTTP_201_CREATED,
        {"Location": location_url},
    )


# ------------------------------------------------------------------
# Read a counter
# ------------------------------------------------------------------
@app.route("/counters/<name>", methods=["GET"])
def read_counters(name):
    """Fetches the current value of a named counter"""
    app.logger.info("Reading counter: %s", name)

    if name not in _counter_store:
        return abort(
            status.HTTP_404_NOT_FOUND,
            f"Counter '{name}' was not found"
        )

    return jsonify(name=name, counter=_counter_store[name])


# ------------------------------------------------------------------
# Increment a counter
# ------------------------------------------------------------------
@app.route("/counters/<name>", methods=["PUT"])
def update_counters(name):
    """Increments the specified counter by one"""
    app.logger.info("Incrementing counter: %s", name)

    if name not in _counter_store:
        return abort(
            status.HTTP_404_NOT_FOUND,
            f"Counter '{name}' was not found"
        )

    _counter_store[name] += 1
    return jsonify(name=name, counter=_counter_store[name])


# ------------------------------------------------------------------
# Delete a counter
# ------------------------------------------------------------------
@app.route("/counters/<name>", methods=["DELETE"])
def delete_counters(name):
    """Removes a counter if it exists; no-op if already gone"""
    app.logger.info("Deleting counter: %s", name)

    if name in _counter_store:
        del _counter_store[name]

    return "", status.HTTP_204_NO_CONTENT


# ------------------------------------------------------------------
# Test utility — resets store
# ------------------------------------------------------------------
def reset_counters():
    """Clears all counters — only used during test runs"""
    global _counter_store  # pylint: disable=global-statement
    if app.testing:
        _counter_store = {}
