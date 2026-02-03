"""应用程序主模块 - 可用于初始化数据或其他启动任务"""

from app import create_app


def init_data():
    """初始化应用数据"""
    pass


if __name__ == '__main__':
    app = create_app()
    with app.app_context():
        init_data()
    
    app.run(host='0.0.0.0', port=5000, debug=True)