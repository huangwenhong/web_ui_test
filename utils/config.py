import os
import yaml

class Config:
    def __init__(self, config_path=None):
        if config_path is None:
            # 默认配置文件路径
            config_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'config.yaml')
        self.config_path = config_path
        self.config = self._load_config()
    
    def _load_config(self):
        """加载配置文件"""
        if not os.path.exists(self.config_path):
            # 如果配置文件不存在，返回默认配置
            return self._get_default_config()
        
        with open(self.config_path, 'r', encoding='utf-8') as f:
            return yaml.safe_load(f) or self._get_default_config()
    
    def _get_default_config(self):
        """默认配置"""
        return {
            'browser': 'chromium',
            'headless': False,
            'base_url': 'https://example.com',
            'timeout': 30000,
            'login': {
                'username': 'test_user',
                'password': 'test_password'
            }
        }
    
    def get(self, key, default=None):
        """获取配置值，支持点分隔符访问嵌套配置"""
        keys = key.split('.')
        value = self.config
        
        try:
            for k in keys:
                value = value[k]
            return value
        except (KeyError, TypeError):
            return default
    
    def set(self, key, value):
        """设置配置值，支持点分隔符访问嵌套配置"""
        keys = key.split('.')
        config = self.config
        
        for k in keys[:-1]:
            if k not in config:
                config[k] = {}
            config = config[k]
        
        config[keys[-1]] = value
    
    def save(self):
        """保存配置到文件"""
        with open(self.config_path, 'w', encoding='utf-8') as f:
            yaml.dump(self.config, f, default_flow_style=False, allow_unicode=True)

# 创建全局配置实例
config = Config()