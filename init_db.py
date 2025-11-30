from app import app, db
from models import User, Task

with app.app_context():
    db.create_all()
    print("Database initialized successfully!")