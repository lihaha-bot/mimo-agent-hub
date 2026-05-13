"""
示例代码 - 用于演示 Code Agent 的审查能力
"""

import json
import os


# 这是一个有典型问题的示例代码
def read_config(path):
    f = open(path, 'r')
    data = json.load(f)
    return data


def process_data(data):
    result = []
    for i in range(len(data)):
        if data[i]['status'] == 'active':
            result.append(data[i])
    return result


def save_result(data, path):
    # 安全隐患：未验证路径
    with open(path, 'w') as f:
        json.dump(data, f)


class UserManager:
    def __init__(self):
        self.users = []

    def add_user(self, name, password):
        # 安全隐患：明文存储密码
        self.users.append({
            'name': name,
            'password': password
        })

    def find_user(self, name):
        for user in self.users:
            if user['name'] == name:
                return user
        return None
