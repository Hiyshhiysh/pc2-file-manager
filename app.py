from flask import Flask
from multiprocessing import Process

app = Flask(__name__)

from routes.home import home_bp
from routes.mods import mods_bp
from routes.api import api_bp

app.register_blueprint(home_bp)
app.register_blueprint(mods_bp)
app.register_blueprint(api_bp)