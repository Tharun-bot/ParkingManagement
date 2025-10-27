from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

db = SQLAlchemy()

class User(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    username = db.Column(db.String(100), nullable=False, unique=True)
    password = db.Column(db.String(120), nullable=False)

    def set_password_hash(self, password):
        self.password_hash = generate_password_hash(self.password)
    
    def check_password_hash(self, password):
        return check_password_hash(self.password_hash, self.password)
    
    