"""应用程序启动入口"""

import os

from app import create_app
from config import config

# 获取配置环境，默认为开发环境
config_name = os.environ.get('FLASK_ENV', 'development')
app = create_app()


if __name__ == '__main__':
    # 仅在直接运行此文件时启动服务器
    app.run(
        host='0.0.0.0',
        port=int(os.environ.get('PORT', 5000)),
        debug=config[config_name].DEBUG
    )