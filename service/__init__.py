"""
Service package initializer.
Sets up the Flask app and attaches routes and logging.
"""
from flask import Flask

app = Flask(__name__)

# Routes and log_handlers must be imported after app is created
from service import routes               # pylint: disable=wrong-import-position,cyclic-import
from service.common import log_handlers  # pylint: disable=wrong-import-position

log_handlers.init_logging(app, "gunicorn.error")

app.logger.info("*" * 70)
app.logger.info("  S E R V I C E   R U N N I N G  ".center(70, "*"))
app.logger.info("*" * 70)
