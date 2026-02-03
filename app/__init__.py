from flask import Flask

from config import Config


def create_app():
    """创建并配置Flask应用实例"""
    app = Flask(__name__)
    app.config.from_object(Config)

    # 注册蓝图
    from app.routes import bp as api_bp
    app.register_blueprint(api_bp)

    return app