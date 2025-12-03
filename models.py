from app import app, db
from datetime import datetime

class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), unique=True, nullable=False)
    date = db.Column(db.Date, nullable=False)
    desc = db.Column(db.String(1000), nullable=False)
    comments = db.relationship('Comment', backref='task', lazy=True)
    
    def __repr__(self):
        return f'{self.title} created on {self.date} with description {self.desc}'

class Comment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    task_id = db.Column(db.Integer, db.ForeignKey('task.id'), nullable=False)
    content = db.Column(db.String(500), nullable=False)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    
    def __repr__(self):
        return f'Comment on task {self.task_id} created on {self.created_at}: {self.content[:50]}...'