from app import app, db
from models import Category, Task

with app.app_context():
    # 创建所有表
    db.create_all()
    
    print("Database initialized successfully!")
