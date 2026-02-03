"""数据模型定义模块"""

from datetime import datetime


class BaseModel:
    """所有模型的基础类"""
    
    def to_dict(self):
        """将模型实例转换为字典格式"""
        # 这里返回对象的属性字典
        result = {}
        # 获取对象的所有属性，排除私有属性和方法
        for attr_name in dir(self):
            if not attr_name.startswith('_'):
                attr_value = getattr(self, attr_name)
                # 如果是datetime对象，则转换为ISO格式字符串
                if isinstance(attr_value, datetime):
                    result[attr_name] = attr_value.isoformat()
                # 如果不是方法或特殊属性，则添加到结果中
                elif not callable(attr_value):
                    result[attr_name] = attr_value
        return result


# 示例模型 - 可根据需要添加更多模型
class User(BaseModel):
    """用户模型示例"""
    
    def __init__(self, username, email, created_at=None):
        self.id = None
        self.username = username
        self.email = email
        self.created_at = created_at or datetime.now()
    
    @classmethod
    def create_sample_data(cls):
        """创建示例数据"""
        return cls(
            username="demo_user",
            email="demo@example.com"
        )