"""路由定义模块"""

from flask import Blueprint, jsonify, request

from app.models import User

bp = Blueprint('api', __name__, url_prefix='/api')


@bp.route('/', methods=['GET'])
def index():
    """API根路径"""
    return jsonify({
        'message': '欢迎使用DemoAPI',
        'version': '1.0.0',
        'status': 'success'
    })


@bp.route('/hello', methods=['GET'])
def hello():
    """示例API端点"""
    name = request.args.get('name', 'World')
    return jsonify({
        'message': f'Hello, {name}!',
        'status': 'success'
    })


@bp.route('/users', methods=['GET'])
def get_users():
    """获取用户列表"""
    # 这里可以连接数据库获取真实数据
    sample_user = User.create_sample_data()
    return jsonify({
        'users': [sample_user.to_dict()],
        'count': 1,
        'status': 'success'
    })


@bp.route('/users', methods=['POST'])
def create_user():
    """创建新用户"""
    data = request.get_json()
    
    if not data or 'username' not in data or 'email' not in data:
        return jsonify({
            'error': '用户名和邮箱是必需的',
            'status': 'error'
        }), 400
    
    user = User(username=data['username'], email=data['email'])
    return jsonify({
        'user': user.to_dict(),
        'message': '用户创建成功',
        'status': 'success'
    }), 201