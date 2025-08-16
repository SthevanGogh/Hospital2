from flask import Flask
from app.database import init_db

app = Flask(__name__)
app.secret_key = "hospital123"

init_db()

from app.views import medico_views, paciente_views