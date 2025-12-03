from app import app, db
from flask import render_template, redirect, url_for, flash, get_flashed_messages
import forms
from models import Task, Comment
from datetime import datetime

@app.route('/')
@app.route('/index')
def index():
    tasks = Task.query.all()
    return render_template('index.html',current_title='Custom Title',tasks=tasks)
    
@app.route('/add',methods=['GET','POST'])
def add():
    form = forms.AddTaskForm()
    if form.validate_on_submit():
        t = Task(title=form.title.data, date=datetime.utcnow(), desc=form.desc.data)
        db.session.add(t)
        db.session.commit()
        flash('Task added to the database')
        return redirect(url_for('index'))
    return render_template('add.html',form=form)

@app.route('/edit/<int:task_id>',methods=['GET','POST'])
def edit(task_id):
    task = Task.query.get(task_id)
    form = forms.AddTaskForm()
    if task:
        if form.validate_on_submit():
            task.title = form.title.data
            task.desc = form.desc.data
            task.date = datetime.utcnow()
            db.session.commit()
            flash('Task has been edited')
            return redirect(url_for('index'))
        form.title.data = task.title
        form.desc.data = task.desc
        return render_template('edit.html',form=form, task_id=task_id)
    else:
        flash('Task not found')
    return redirect(url_for('index'))

@app.route('/delete=/<int:task_id>',methods=['GET','POST'])
def delete(task_id):
    task = Task.query.get(task_id)
    form = forms.DeleteTaskForm()
    if task:
        if form.validate_on_submit():
            db.session.delete(task)
            db.session.commit()
            flash('Task has been deleted')
            return redirect(url_for('index'))

        return render_template('delete.html',form=form, task_id=task_id, title=task.title)
    else:
        flash('Task not found')
    return redirect(url_for('index'))

@app.route('/task/<int:task_id>', methods=['GET', 'POST'])
def task_detail(task_id):
    task = Task.query.get(task_id)
    form = forms.CommentForm()
    if task:
        if form.validate_on_submit():
            comment = Comment(task_id=task_id, content=form.content.data)
            db.session.add(comment)
            db.session.commit()
            flash('Comment added successfully')
            return redirect(url_for('task_detail', task_id=task_id))
        comments = Comment.query.filter_by(task_id=task_id).order_by(Comment.created_at.desc()).all()
        return render_template('task_detail.html', task=task, form=form, comments=comments)
    else:
        flash('Task not found')
        return redirect(url_for('index'))

@app.route('/comment/delete/<int:comment_id>', methods=['POST'])
def delete_comment(comment_id):
    comment = Comment.query.get(comment_id)
    if comment:
        task_id = comment.task_id
        db.session.delete(comment)
        db.session.commit()
        flash('Comment deleted successfully')
        return redirect(url_for('task_detail', task_id=task_id))
    else:
        flash('Comment not found')
        return redirect(url_for('index'))
