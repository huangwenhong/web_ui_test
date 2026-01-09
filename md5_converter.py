import hashlib

# 要转换的字符串
input_str = "Dj@#@cps123456"

# 计算MD5值
md5_hash = hashlib.md5()
md5_hash.update(input_str.encode('utf-8'))
md5_value = md5_hash.hexdigest()

print(f"原始字符串: {input_str}")
print(f"MD5加密值: {md5_value}")