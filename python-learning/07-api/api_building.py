"""
Python API 构建示例
演示使用Flask和FastAPI构建REST API的各种方法
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from werkzeug.exceptions import HTTPException
import json
from datetime import datetime
import uuid

# 1. 基础Flask API
print("=== 基础Flask API（BASIC FLASK API） ===")

# 创建Flask应用实例
app = Flask(__name__)
# 启用CORS（跨域资源共享），允许前端跨域访问API
CORS(app)  # 为所有路由启用CORS

# 内存存储（仅用于演示，生产环境应使用数据库）
users = []
posts = []

@app.route('/')
def home():
    """首页路由 - 返回API基本信息"""
    return jsonify({
        "message": "欢迎使用Python学习API",
        "version": "1.0.0",
        "endpoints": ["/users", "/posts"],  # 可用的API端点
        "description": "这是一个基础的Flask API示例"
    })

@app.route('/users', methods=['GET', 'POST'])
def handle_users():
    """用户路由处理器 - 处理用户的创建和查询"""
    if request.method == 'POST':
        # 创建新用户
        # 从请求体获取JSON数据
        data = request.get_json()

        # 构建用户对象
        user = {
            "id": str(uuid.uuid4()),  # 使用UUID生成唯一ID
            "name": data.get("name"),  # 获取姓名
            "email": data.get("email"),  # 获取邮箱
            "created_at": datetime.utcnow().isoformat()  # 创建时间（ISO格式）
        }

        # 将用户添加到列表
        users.append(user)

        # 返回成功响应，状态码201（Created）
        return jsonify({"message": "用户创建成功", "user": user}), 201

    # GET请求：获取所有用户
    return jsonify({"users": users})

@app.route('/users/<user_id>', methods=['GET', 'PUT', 'DELETE'])
def handle_user(user_id):
    """单个用户路由处理器 - 处理单个用户的查询、更新和删除"""
    # 从用户列表中查找指定ID的用户
    user = next((u for u in users if u["id"] == user_id), None)

    # 如果用户不存在，返回404错误
    if not user:
        return jsonify({"error": "用户不存在"}), 404

    # 处理不同HTTP方法
    if request.method == 'GET':
        # GET方法：返回单个用户信息
        return jsonify({"user": user})

    elif request.method == 'PUT':
        # PUT方法：更新用户信息
        data = request.get_json()

        # 更新用户字段（保留原值，如果新值不存在）
        user.update({
            "name": data.get("name", user["name"]),
            "email": data.get("email", user["email"]),
            "updated_at": datetime.utcnow().isoformat()  # 更新时间
        })

        return jsonify({"message": "用户信息更新成功", "user": user})

    elif request.method == 'DELETE':
        # DELETE方法：删除用户
        users.remove(user)
        return jsonify({"message": "用户删除成功"})

# Flask应用的主入口点
if __name__ == '__main__':
    print("启动基础Flask API...")
    print("API将在 http://localhost:5000 可用")
    print("按 Ctrl+C 停止服务器")

    # 测试API的命令说明（实际使用中，你应该运行 'python api_building.py'）
    print("\n测试API命令（使用curl）:")
    print("1. 创建用户:")
    print("   curl -X POST -H 'Content-Type: application/json' \\\n        -d '{\"name\":\"张三\",\"email\":\"zhangsan@example.com\"}' \\\n        http://localhost:5000/users")
    print("2. 获取所有用户:")
    print("   curl http://localhost:5000/users")
    print("3. 获取单个用户:")
    print("   curl http://localhost:5000/users/<user_id>")
    print("4. 更新用户:")
    print("   curl -X PUT -H 'Content-Type: application/json' \\\n        -d '{\"name\":\"李四\"}' \\\n        http://localhost:5000/users/<user_id>")
    print("5. 删除用户:")
    print("   curl -X DELETE http://localhost:5000/users/<user_id>")

    print("\n或者使用Python的requests库测试:")
    print("# 创建用户")
    print("import requests")
    print("response = requests.post('http://localhost:5000/users', \\\n    json={'name': '王五', 'email': 'wangwu@example.com'})")
    print("print(response.json())")

    # 注意：这里只是打印测试命令，实际启动需要取消注释下面这行
    # app.run(debug=True, port=5000)

# 2. 带有错误处理和数据验证的Flask API
print("\n=== 带有错误处理和数据验证的Flask API（FLASK WITH ERROR HANDLING AND VALIDATION） ===")

# 自定义验证异常类
class ValidationError(HTTPException):
    """
    自定义验证异常
    用于数据验证失败时抛出
    """
    def __init__(self, error_message):
        # 设置错误响应
        self.response = jsonify({
            "error": "验证错误",  # 错误类型
            "message": error_message,  # 错误详情
            "status_code": 400  # HTTP状态码
        })
        self.response.status_code = 400

# 创建第二个Flask应用实例
app2 = Flask(__name__)
CORS(app2)

# 数据存储（学生数据）
students = []

@app2.route('/students', methods=['POST'])
def create_student():
    """
    创建新学生，包含数据验证
    验证逻辑：检查必填字段、年龄范围、成绩格式
    """
    try:
        # 获取JSON数据
        data = request.get_json()

        # 验证必填字段
        required_fields = ["name", "age", "grade"]
        for field in required_fields:
            if field not in data:
                raise ValidationError(f"缺少必填字段: {field}")

        # 验证年龄（必须是正整数）
        if not isinstance(data["age"], int) or data["age"] <= 0:
            raise ValidationError("年龄必须是正整数")

        # 验证成绩（必须是A-F中的一个字母）
        if data["grade"] not in ["A", "B", "C", "D", "F"]:
            raise ValidationError("成绩必须是 A, B, C, D, F 中的一个")

        # 创建学生对象
        student = {
            "id": str(uuid.uuid4()),
            "name": data["name"],
            "age": data["age"],
            "grade": data["grade"],
            "created_at": datetime.utcnow().isoformat()
        }

        # 将学生添加到列表
        students.append(student)

        # 返回成功响应
        return jsonify({"message": "学生创建成功", "student": student}), 201

    except ValidationError as e:
        # 返回验证错误
        return e.response
    except Exception as e:
        # 处理其他异常（如JSON解析错误）
        return jsonify({"error": "内部服务器错误", "message": str(e)}), 500

@app2.route('/students', methods=['GET'])
def get_students():
    """
    获取所有学生，支持过滤和查询
    可按年级和年龄范围过滤
    """
    try:
        # 获取查询参数
        grade_filter = request.args.get('grade')  # 按年级过滤
        age_min = request.args.get('age_min', type=int)  # 最小年龄
        age_max = request.args.get('age_max', type=int)  # 最大年龄

        # 创建学生副本进行过滤
        filtered_students = students.copy()

        # 应用过滤器
        if grade_filter:
            # 按年级过滤
            filtered_students = [s for s in filtered_students if s["grade"] == grade_filter]

        if age_min:
            # 按最小年龄过滤
            filtered_students = [s for s in filtered_students if s["age"] >= age_min]

        if age_max:
            # 按最大年龄过滤
            filtered_students = [s for s in filtered_students if s["age"] <= age_max]

        # 返回过滤后的学生列表和元数据
        return jsonify({
            "students": filtered_students,
            "total": len(filtered_students),  # 过滤后的总数
            "total_all": len(students),  # 全部学生总数
            "filters_applied": {
                "grade": grade_filter,
                "age_min": age_min,
                "age_max": age_max
            }
        })

    except Exception as e:
        # 处理异常（如类型转换错误）
        return jsonify({"error": "内部服务器错误", "message": str(e)}), 500

@app2.route('/students/<student_id>', methods=['GET'])
def get_student(student_id):
    """
    获取单个学生的详细信息
    根据学生ID查找学生
    """
    # 使用生成器表达式查找学生
    student = next((s for s in students if s["id"] == student_id), None)

    # 如果学生不存在，返回404错误
    if not student:
        return jsonify({"error": "学生不存在"}), 404

    # 返回学生信息
    return jsonify({"student": student})

# 3. FastAPI示例
print("\n=== FastAPI示例（FASTAPI EXAMPLE） ===")

from fastapi import FastAPI, HTTPException, Depends, Path
from pydantic import BaseModel, EmailStr
from typing import List, Optional

# 创建FastAPI应用实例
app3 = FastAPI(
    title="Python学习API",
    description="使用FastAPI构建的现代REST API",
    version="1.0.0"
)

# Pydantic模型用于数据验证（FastAPI的核心特性）
class User(BaseModel):
    """
    用户数据模型
    使用类型注解实现自动验证和文档生成
    """
    name: str  # 姓名，必填字符串
    email: EmailStr  # 邮箱，必填且自动验证邮箱格式
    age: int  # 年龄，必填整数

class UserUpdate(BaseModel):
    """
    用户更新数据模型
    所有字段都是可选的，部分更新
    """
    name: Optional[str] = None  # 可选的姓名
    email: Optional[EmailStr] = None  # 可选的邮箱
    age: Optional[int] = None  # 可选的年龄

# 内存数据库（演示用）
users_db = []

@app3.get("/")
async def read_root():
    """
    根端点
    返回API基本信息
    """
    return {"message": "欢迎使用FastAPI", "version": "1.0"}

@app3.post("/users", response_model=dict)
async def create_user(user: User):
    """
    创建新用户
    使用Pydantic模型自动验证输入数据
    """
    # 创建新用户对象
    new_user = {
        "id": str(uuid.uuid4()),  # 生成唯一ID
        "name": user.name,
        "email": user.email,
        "age": user.age,
        "created_at": datetime.utcnow().isoformat()
    }
    # 添加到数据库
    users_db.append(new_user)
    # 返回成功响应
    return {"message": "用户创建成功", "user": new_user}

@app3.get("/users", response_model=dict)
async def get_users(skip: int = 0, limit: int = 10):
    """
    获取用户列表，支持分页
    参数：
        skip: 跳过的数量（分页偏移）
        limit: 返回的最大数量（每页大小）
    """
    # 计算分页范围
    return {
        "users": users_db[skip:skip + limit],  # 分页后的用户列表
        "total": len(users_db),  # 总用户数
        "skip": skip,  # 跳过的数量
        "limit": limit  # 每页大小
    }

@app3.get("/users/{user_id}", response_model=dict)
async def get_user(user_id: str):
    """
    获取单个用户
    参数：
        user_id: 用户的唯一标识符
    """
    # 查找用户
    user = next((u for u in users_db if u["id"] == user_id), None)
    # 如果用户不存在，抛出HTTP异常
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")
    return {"user": user}

@app3.put("/users/{user_id}", response_model=dict)
async def update_user(user_id: str, user_update: UserUpdate):
    """
    更新用户信息
    支持部分更新（只更新提供的字段）
    """
    # 查找用户
    user = next((u for u in users_db if u["id"] == user_id), None)
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")

    # 更新用户字段（只更新非空值）
    if user_update.name is not None:
        user["name"] = user_update.name
    if user_update.email is not None:
        user["email"] = user_update.email
    if user_update.age is not None:
        user["age"] = user_update.age

    # 更新时间戳
    user["updated_at"] = datetime.utcnow().isoformat()

    return {"message": "用户信息更新成功", "user": user}

@app3.delete("/users/{user_id}", response_model=dict)
async def delete_user(user_id: str):
    """
    删除用户
    从数据库中移除指定用户
    """
    global users_db  # 声明使用全局变量
    # 查找用户
    user = next((u for u in users_db if u["id"] == user_id), None)
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")

    # 删除用户
    users_db.remove(user)
    return {"message": "用户删除成功"}

# 4. 带认证的API
print("\n=== 带认证的API（API WITH AUTHENTICATION） ===")

from flask_httpauth import HTTPBasicAuth
from werkzeug.security import generate_password_hash, check_password_hash

# 创建HTTP Basic认证器
auth = HTTPBasicAuth()

# 用户数据库（演示用，生产环境应使用真实数据库）
# 存储用户名和密码哈希
users_db = {
    "admin": generate_password_hash("admin123"),  # 管理员账户
    "user1": generate_password_hash("password1"),  # 普通用户账户
    "demo": generate_password_hash("demo123")  # 演示账户
}

@auth.verify_password
def verify_password(username, password):
    """
    验证用户密码
    这是认证回调函数，用于验证用户提供的凭据
    """
    # 检查用户是否存在且密码正确
    if username in users_db and check_password_hash(users_db[username], password):
        return username  # 返回用户名表示认证成功

# 创建带有认证功能的Flask应用
app4 = Flask(__name__)
CORS(app4)

@app4.route('/protected')
@auth.login_required
def protected():
    """
    受保护的路由
    只有通过认证的用户才能访问
    """
    return jsonify({
        "message": "这是一个受保护的端点",
        "user": auth.current_user(),  # 获取当前用户
        "access_time": datetime.utcnow().isoformat()
    })

@app4.route('/admin')
@auth.login_required
def admin():
    """
    管理员专用路由
    只有管理员用户才能访问
    """
    current_user = auth.current_user()
    # 检查是否为管理员
    if current_user != "admin":
        return jsonify({"error": "需要管理员权限"}), 403  # 403 Forbidden

    return jsonify({
        "message": "欢迎，管理员！",
        "user": current_user,
        "admin_rights": ["user_management", "system_config", "audit_log"]
    })

# 更多认证相关路由示例
@app4.route('/profile')
@auth.login_required
def profile():
    """
    用户个人资料端点
    返回当前认证用户的个人信息
    """
    current_user = auth.current_user()
    # 查找用户详情（这里简化处理）
    user_info = {"username": current_user}
    return jsonify({
        "message": "用户个人资料",
        "user": user_info
    })

# 认证测试说明
print("\n认证API测试说明:")
print("1. 访问受保护端点:")
print("   curl -u admin:admin123 http://localhost:5000/protected")
print("   curl -u user1:password1 http://localhost:5000/protected")
print("2. 访问管理员专用端点:")
print("   curl -u admin:admin123 http://localhost:5000/admin")
print("3. 无效凭据（应返回401）:")
print("   curl -u wrong:wrong http://localhost:5000/protected")

# 5. RESTful API最佳实践
print("\n=== RESTful API最佳实践（RESTFUL API BEST PRACTICES） ===")

class RestAPI:
    """
    RESTful API示例，展示了API设计的最佳实践
    实现了资源的CRUD操作，遵循REST原则
    """

    def __init__(self):
        """初始化API资源存储"""
        # 按资源类型组织数据
        self.resources = {
            "users": [],     # 用户资源
            "posts": [],     # 文章资源
            "comments": []   # 评论资源
        }
        self.next_id = 1  # 用于分配唯一ID

    def create_resource(self, resource_type, data):
        """
        创建新资源
        实现POST方法，创建新资源并返回201状态码
        """
        # 检查资源类型是否有效
        if resource_type not in self.resources:
            return None, 404  # 资源类型不存在

        # 创建资源对象
        resource = {
            "id": self.next_id,
            "data": data,
            "created_at": datetime.utcnow().isoformat()
        }

        # 将资源添加到对应列表
        self.resources[resource_type].append(resource)
        self.next_id += 1  # 递增ID计数器

        return resource, 201  # 返回资源和201 Created状态码

    def get_resources(self, resource_type, filters=None):
        """
        获取所有资源，支持过滤
        实现GET方法，获取资源列表
        """
        # 检查资源类型
        if resource_type not in self.resources:
            return None, 404

        # 获取资源列表
        resources = self.resources[resource_type]

        # 应用过滤器
        if filters:
            for key, value in filters.items():
                # 只保留包含指定键且值匹配的资源
                resources = [r for r in resources
                           if key in r["data"] and r["data"][key] == value]

        return resources, 200  # 返回资源列表和200 OK状态码

    def get_resource(self, resource_type, resource_id):
        """
        获取单个特定资源
        实现GET方法，获取单个资源
        """
        # 检查资源类型
        if resource_type not in self.resources:
            return None, 404

        # 查找特定资源
        resource = next((r for r in self.resources[resource_type]
                        if r["id"] == resource_id), None)

        # 如果资源不存在，返回404
        if not resource:
            return None, 404

        return resource, 200

    def update_resource(self, resource_type, resource_id, data):
        """
        更新资源
        实现PUT/PATCH方法，更新现有资源
        """
        # 检查资源类型
        if resource_type not in self.resources:
            return None, 404

        # 查找并更新资源
        for resource in self.resources[resource_type]:
            if resource["id"] == resource_id:
                # 更新资源数据
                resource["data"].update(data)
                resource["updated_at"] = datetime.utcnow().isoformat()  # 更新时间戳
                return resource, 200

        return None, 404  # 资源不存在

    def delete_resource(self, resource_type, resource_id):
        """
        删除资源
        实现DELETE方法，删除资源
        """
        # 检查资源类型
        if resource_type not in self.resources:
            return None, 404

        # 查找并删除资源
        for i, resource in enumerate(self.resources[resource_type]):
            if resource["id"] == resource_id:
                del self.resources[resource_type][i]
                return True, 200

        return None, 404  # 资源不存在

# RESTful API的最佳实践总结
print("\nRESTful API设计原则:")
print("1. 资源导向：使用名词表示资源（如/users, /posts）")
print("2. HTTP方法语义：")
print("   GET - 查询资源（安全、幂等）")
print("   POST - 创建资源（不安全、不幂等）")
print("   PUT - 更新资源（安全、幂等）")
print("   DELETE - 删除资源（安全、幂等）")
print("3. 统一返回格式：使用标准HTTP状态码")
print("4. 版本控制：URL路径包含版本（/api/v1/users）")
print("5. 分页和过滤：使用查询参数控制返回数据")
print("6. 缓存控制：使用Cache-Control头")
print("7. 错误处理：返回有意义的错误信息")
print("8. 文档：提供API文档（如Swagger/OpenAPI）")

# 测试RESTful API
print("\n测试RESTful API的CRUD操作...")
api = RestAPI()

# 创建资源
print("\n1. 创建资源:")
user, status = api.create_resource("users", {"name": "张三", "email": "zhangsan@example.com"})
print(f"创建用户: {user}, 状态码: {status}")

post, status = api.create_resource("posts", {"title": "你好世界", "content": "这是我的第一篇文章"})
print(f"创建文章: {post}, 状态码: {status}")

# 获取资源列表
print("\n2. 获取资源列表:")
users, status = api.get_resources("users")
print(f"所有用户: 状态码={status}, 数量={len(users)}")

posts, status = api.get_resources("posts")
print(f"所有文章: 状态码={status}, 数量={len(posts)}")

# 获取单个资源
print("\n3. 获取单个资源:")
post, status = api.get_resource("posts", 1)
print(f"获取文章ID=1: {post['data']['title'] if post else '未找到'}, 状态码: {status}")

# 更新资源
print("\n4. 更新资源:")
updated, status = api.update_resource("users", 1, {"email": "zhangsan.new@example.com"})
print(f"更新用户ID=1: {updated['data'] if updated else '未找到'}, 状态码: {status}")

# 过滤资源
print("\n5. 过滤资源:")
filtered_users, status = api.get_resources("users", filters={"name": "张三"})
print(f"过滤后的用户: 状态码={status}, 数量={len(filtered_users)}")

# 创建更多资源进行测试
api.create_resource("users", {"name": "李四", "email": "lisi@example.com"})
api.create_resource("posts", {"title": "Python学习", "content": "Python是一门很棒的语言"})
api.create_resource("posts", {"title": "API设计", "content": "RESTful API设计很重要"})

# 删除资源
print("\n6. 删除资源:")
deleted, status = api.delete_resource("posts", 1)
print(f"删除文章ID=1: {deleted}, 状态码: {status}")

# 再次获取验证删除
post, status = api.get_resource("posts", 1)
print(f"验证删除: 文章ID=1存在: {'是' if post else '否'}, 状态码: {status}")

# 统计资源数量
print("\n7. 资源统计:")
total_users, _ = api.get_resources("users")
total_posts, _ = api.get_resources("posts")
print(f"最终统计: 用户={len(total_users)}, 文章={len(total_posts)}")

# 6. API文档生成
print("\n=== API文档生成（API DOCUMENTATION） ===")

def generate_api_docs():
    """Generate API documentation"""
    docs = {
        "title": "Python Learning API",
        "version": "1.0",
        "description": "A comprehensive API for learning Python web development",
        "endpoints": [
            {
                "path": "/",
                "method": "GET",
                "description": "Get API information",
                "parameters": {},
                "response": {
                    "message": "string",
                    "version": "string",
                    "endpoints": ["string"]
                }
            },
            {
                "path": "/users",
                "method": "GET",
                "description": "Get all users",
                "parameters": {
                    "optional": {
                        "name": "name",
                        "type": "string",
                        "description": "Filter by name"
                    }
                },
                "response": {
                    "users": ["array of users"],
                    "total": "number"
                }
            },
            {
                "path": "/users",
                "method": "POST",
                "description": "Create a new user",
                "parameters": {
                    "required": {
                        "name": "string",
                        "email": "string",
                        "age": "number"
                    }
                },
                "response": {
                    "message": "string",
                    "user": "object"
                }
            }
        ],
        "authentication": {
            "type": "HTTP Basic Auth",
            "credentials": {
                "username": "string",
                "password": "string"
            }
        }
    }

    return docs

# 生成并显示API文档
api_docs = generate_api_docs()
print("API文档:")
print(json.dumps(api_docs, indent=2, ensure_ascii=False))

# API文档的重要性说明
print("\nAPI文档的重要性:")
print("1. 提高API可用性 - 让开发者更容易理解和使用")
print("2. 减少支持成本 - 减少重复的问题咨询")
print("3. 加速开发 - 提供清晰的接口说明")
print("4. 版本管理 - 记录API的变更历史")
print("5. 自动化生成 - 使用Swagger/OpenAPI自动生成文档")
print("6. 实时验证 - 根据文档验证API实现的一致性")

print("\n=== API构建示例结束 ===")