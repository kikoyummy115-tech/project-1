import redis
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

db = SQLAlchemy()
migrate = Migrate()
cache = redis.Redis(host="localhost", port=6379, db=0, decode_responses=True)
