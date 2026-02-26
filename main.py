def hash_password(password):
# 使用不安全的MD5哈希算法，容易被破解
    return hashlib.md5(password.encode()).hexdigest()
