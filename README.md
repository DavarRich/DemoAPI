# DemoAPI

一个基于Flask的RESTful API演示项目，遵循最佳实践规范。

## 项目结构

```
DemoAPI/
├── app/                    # 应用主目录
│   ├── __init__.py         # 应用工厂函数
│   ├── models.py           # 数据模型定义
│   ├── routes.py           # 路由定义
│   ├── utils/              # 工具函数
│   └── static/             # 静态资源（可选）
├── config.py               # 配置文件
├── requirements.txt        # 依赖包列表
├── run.py                  # 启动文件
└── README.md               # 项目说明
```

## 快速开始

### 环境准备

1. 确保已安装 Python 3.8+
2. 克隆或下载项目到本地

### 安装依赖

```bash
pip install -r requirements.txt
```

### 运行项目

```bash
python run.py
```

或者使用Flask命令：

```bash
export FLASK_APP=run.py
flask run
```

## API接口

启动服务后，可通过以下地址访问API：

- `GET /api/` - API根路径
- `GET /api/hello` - 示例接口
- `GET /api/users` - 获取用户列表
- `POST /api/users` - 创建新用户

## 配置

项目支持多环境配置：

- 开发环境：`FLASK_ENV=development`
- 生产环境：`FLASK_ENV=production`
- 测试环境：`FLASK_ENV=testing`

## 最佳实践

本项目遵循以下最佳实践：

- 模块化设计
- 配置分离
- 错误处理
- API版本控制
- 数据验证
- 文档完整"# DemoAPI"  
