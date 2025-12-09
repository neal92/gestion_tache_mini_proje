import os
import sys

# Ensure the parent directory of this project folder is on sys.path so
# imports like `from Gestion_Tâche.routes...` work even when running
# python app.py from inside the project folder.
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))

from flask import Flask

try:
    from Gestion_Tâche.routes.tache_routes import tache_bp
except Exception:
    # Fallback: try importing the local module path if package imports fail
    from routes.tache_routes import tache_bp


app = Flask(__name__, template_folder=os.path.join(HERE, 'templates'))
app.register_blueprint(tache_bp)
app.secret_key = 'dev-secret-key'


if __name__ == '__main__':
    # Run dev server
    app.run(host='127.0.0.1', port=5000, debug=True)
