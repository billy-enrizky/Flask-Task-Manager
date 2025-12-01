from app import app, db
from datetime import datetime

class Category(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), unique=True, nullable=False)
    
    # 建立与Task的一对多关系
    tasks = db.relationship('Task', backref='category', lazy=True)
    
    def __repr__(self):
        return f'Category({self.name})'

class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), unique=True, nullable=False)
    date = db.Column(db.Date, nullable=False)
    desc = db.Column(db.String(1000), nullable=False)
    
    # 增加category_id外键
    category_id = db.Column(db.Integer, db.ForeignKey('category.id'), nullable=True)
    
    def __repr__(self):
        return f'{self.title} created on {self.date} with description {self.desc}'