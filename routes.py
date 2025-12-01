from app import app, db
from flask import render_template, redirect, url_for, flash, get_flashed_messages, request
import forms
from models import Task, Category
from datetime import datetime

@app.route('/')
@app.route('/index')
def index():
    # 获取分类筛选参数
    category_id = request.args.get('category')
    
    if category_id and category_id.isdigit():
        category_id = int(category_id)
        if category_id == 0:
            # 显示所有任务
            tasks = Task.query.all()
        else:
            # 按指定分类筛选任务
            tasks = Task.query.filter_by(category_id=category_id).all()
    else:
        # 默认显示所有任务
        tasks = Task.query.all()
    
    # 获取所有分类用于下拉框
    categories = Category.query.all()
    
    return render_template('index.html', current_title='Custom Title', tasks=tasks, categories=categories)
    
@app.route('/add',methods=['GET','POST'])
def add():
    form = forms.AddTaskForm()
    
    # 加载分类选项
    categories = Category.query.all()
    form.category.choices = [(0, 'No Category')] + [(c.id, c.name) for c in categories]
    
    if form.validate_on_submit():
        category_id = form.category.data if form.category.data != 0 else None
        t = Task(title=form.title.data, date=datetime.utcnow(), desc=form.desc.data, category_id=category_id)
        db.session.add(t)
        db.session.commit()
        flash('Task added to the database')
        return redirect(url_for('index'))
    
    return render_template('add.html', form=form)

@app.route('/edit/<int:task_id>',methods=['GET','POST'])
def edit(task_id):
    task = Task.query.get(task_id)
    form = forms.AddTaskForm()
    
    if task:
        # 加载分类选项
        categories = Category.query.all()
        form.category.choices = [(0, 'No Category')] + [(c.id, c.name) for c in categories]
        
        if form.validate_on_submit():
            task.title = form.title.data
            task.desc = form.desc.data
            task.date = datetime.utcnow()
            task.category_id = form.category.data if form.category.data != 0 else None
            db.session.commit()
            flash('Task has been edited')
            return redirect(url_for('index'))
        
        # 填充表单数据
        form.title.data = task.title
        form.desc.data = task.desc
        form.category.data = task.category_id if task.category_id else 0
        
        return render_template('edit.html', form=form, task_id=task_id)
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

# 分类管理路由
@app.route('/categories')
def categories():
    categories = Category.query.all()
    return render_template('categories.html', categories=categories)

@app.route('/categories/add', methods=['GET', 'POST'])
def add_category():
    form = forms.CategoryForm()
    if form.validate_on_submit():
        # 检查分类是否已存在
        existing_category = Category.query.filter_by(name=form.name.data).first()
        if existing_category:
            flash('Category already exists')
        else:
            category = Category(name=form.name.data)
            db.session.add(category)
            db.session.commit()
            flash('Category added successfully')
            return redirect(url_for('categories'))
    return render_template('add_category.html', form=form)

@app.route('/categories/edit/<int:category_id>', methods=['GET', 'POST'])
def edit_category(category_id):
    category = Category.query.get(category_id)
    if not category:
        flash('Category not found')
        return redirect(url_for('categories'))
    
    form = forms.CategoryForm()
    if form.validate_on_submit():
        # 检查分类是否已存在（排除当前分类）
        existing_category = Category.query.filter(Category.name == form.name.data, Category.id != category_id).first()
        if existing_category:
            flash('Category already exists')
        else:
            category.name = form.name.data
            db.session.commit()
            flash('Category updated successfully')
            return redirect(url_for('categories'))
    
    # 填充表单数据
    form.name.data = category.name
    return render_template('edit_category.html', form=form, category_id=category_id)

@app.route('/categories/delete/<int:category_id>', methods=['GET', 'POST'])
def delete_category(category_id):
    category = Category.query.get(category_id)
    if not category:
        flash('Category not found')
        return redirect(url_for('categories'))
    
    # 检查是否有任务关联到该分类
    if category.tasks:
        flash('Cannot delete category with associated tasks')
        return redirect(url_for('categories'))
    
    if request.method == 'POST':
        db.session.delete(category)
        db.session.commit()
        flash('Category deleted successfully')
        return redirect(url_for('categories'))
    
    return render_template('delete_category.html', category=category)
