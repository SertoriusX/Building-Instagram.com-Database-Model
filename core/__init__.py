from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

import os
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI']='sqlite:///myDatabase.db' 

db=SQLAlchemy(app)
migrate = Migrate(app,db)

from .models import *
from .routers import *

