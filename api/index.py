import sys, os

# Make backend importable
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'backend'))

from server import app, init_db
init_db()

app.debug = False
