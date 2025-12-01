from app import app, db
from sqlalchemy import text
from models import Task, Category

with app.app_context():
    # 检查Task表是否已经有category_id列
    inspector = db.inspect(db.engine)
    columns = inspector.get_columns('task')
    has_category_id = any(col['name'] == 'category_id' for col in columns)
    
    if not has_category_id:
        # 为Task表添加category_id列
        with db.engine.connect() as connection:
            connection.execute(text('ALTER TABLE task ADD COLUMN category_id INTEGER'))
        print("Added category_id column to task table successfully!")
    
    # 检查Category表是否存在
    tables = inspector.get_table_names()
    if 'category' not in tables:
        # 创建Category表
        db.create_all()
        print("Created category table successfully!")
    
    print("Database migration completed successfully!")
