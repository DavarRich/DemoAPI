"""通用工具函数"""


def validate_email(email):
    """验证邮箱格式"""
    import re
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None


def format_response(data=None, message="", status="success", code=200):
    """统一响应格式"""
    response = {
        'status': status,
        'message': message,
        'data': data
    }
    if data is None:
        del response['data']
    return response, code


def paginate_query(query, page=1, per_page=20, max_per_page=100):
    """分页查询辅助函数"""
    per_page = min(per_page, max_per_page)
    return query.paginate(
        page=page, 
        per_page=per_page, 
        error_out=False
    )


def get_current_timestamp():
    """获取当前时间戳"""
    from datetime import datetime
    return datetime.now().timestamp()