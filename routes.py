from app import app, db
from flask import render_template, redirect, url_for, flash, request
from flask_login import login_user, login_required, logout_user, current_user
import forms
from models import Task, User
from datetime import datetime

# 注册路由
@app.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    form = forms.RegisterForm()
    if form.validate_on_submit():
        user = User(username=form.username.data)
        user.set_password(form.password.data)
        db.session.add(user)
        db.session.commit()
        flash('Congratulations, you are now a registered user!')
        return redirect(url_for('login'))
    return render_template('register.html', title='Register', form=form)

# 登录路由
@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    form = forms.LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data).first()
        if user is None or not user.check_password(form.password.data):
            flash('Invalid username or password')
            return redirect(url_for('login'))
        login_user(user)
        next_page = request.args.get('next')
        return redirect(next_page) if next_page else redirect(url_for('index'))
    return render_template('login.html', title='Sign In', form=form)

# 登出路由
@app.route('/logout')
def logout():
    logout_user()
    return redirect(url_for('index'))

# 任务列表路由
@app.route('/')
@app.route('/index')
@login_required
def index():
    # 只显示当前用户的任务
    tasks = Task.query.filter_by(user_id=current_user.id).all()
    return render_template('index.html', current_title='Custom Title', tasks=tasks)
    
# 添加任务路由
@app.route('/add', methods=['GET','POST'])
@login_required
def add():
    form = forms.AddTaskForm()
    if form.validate_on_submit():
        # 创建任务时关联到当前用户
        t = Task(title=form.title.data, date=datetime.utcnow(), desc=form.desc.data, user_id=current_user.id)
        db.session.add(t)
        db.session.commit()
        flash('Task added to the database')
        return redirect(url_for('index'))
    return render_template('add.html', form=form)

# 编辑任务路由
@app.route('/edit/<int:task_id>', methods=['GET','POST'])
@login_required
def edit(task_id):
    # 只查询当前用户的任务
    task = Task.query.filter_by(id=task_id, user_id=current_user.id).first()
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
        return render_template('edit.html', form=form, task_id=task_id)
    else:
        flash('Task not found or you don\'t have permission to edit it')
    return redirect(url_for('index'))

# 删除任务路由
@app.route('/delete/<int:task_id>', methods=['GET','POST'])
@login_required
def delete(task_id):
    # 只查询当前用户的任务
    task = Task.query.filter_by(id=task_id, user_id=current_user.id).first()
    form = forms.DeleteTaskForm()
    if task:
        if form.validate_on_submit():
            db.session.delete(task)
            db.session.commit()
            flash('Task has been deleted')
            return redirect(url_for('index'))
        return render_template('delete.html', form=form, task_id=task_id, title=task.title)
    else:
        flash('Task not found or you don\'t have permission to delete it')
    return redirect(url_for('index'))
