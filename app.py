from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager

app = Flask(__name__)

app.config['SECRET_KEY'] = 'secret-key'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///data.db'

# 初始化扩展
db = SQLAlchemy(app)
login_manager = LoginManager(app)
login_manager.login_view = 'login'  # 设置登录视图
login_manager.login_message_category = 'info'

# 用户加载器函数 - 延迟导入避免循环引用
@login_manager.user_loader
def load_user(user_id):
    from models import User
    return User.query.get(int(user_id))

# 导入路由 - 放在最后以避免循环导入
from routes import *

# 创建数据库表 - 在应用启动时创建
if __name__ == '__main__':
    with app.app_context():
        from models import User, Task
        db.create_all()
    app.run(debug=True, host='0.0.0.0')
