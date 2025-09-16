from .base import BasicAgent 
import sys
from pathlib import Path 

sys.path.append(str(Path(__file__).parent))
from utils import Logger, ConfigManager



class AgentRegistry:

    def __init__(self, config_file: str = "config.json"):
        """
        初始化代理注册表
        
        Args:
            config_file (str): 配置文件路径
        """
        self.config = ConfigManager(config_file)
        self.logger = Logger("AgentRegistry")
        self._agents = {}
        self._agent_configs = {}
        self._load_agent_configs()
        self._register_default_agents()


    def register_agent(self, agent_type: str, agent_class, metadata: dict = None):
        """
        注册代理类型
        
        Args:
            agent_type (str): 代理类型名称
            agent_class: 代理类
            metadata (dict): 代理元数据
        """
        self._agents[agent_type] = {
            'class': agent_class,
            'metadata': metadata or {},
            'registered_at': self.logger.name  # 可以记录注册时间
        }
        self.logger.info(f"注册代理: {agent_type}")


    def _load_agent_configs(self):
        """加载代理配置"""
        # 从配置文件中获取代理配置
        self._agent_configs = self.config.get('agents', {})
        self.logger.info(f"加载了 {len(self._agent_configs)} 个代理配置")
    
    def _register_default_agents(self):
        """注册默认代理"""
        # 注册基础代理
        self.register_agent('basic', BasicAgent, {
            'description': '基础代理，提供核心API调用功能',
            'version': '1.0.0',
            'capabilities': ['text_generation', 'api_calling'],
            'config': self._agent_configs.get('basic', {})
        })
        
        # 动态加载其他代理
        self._load_specialized_agents()
    

    
    def create_agent(self, agent_type: str, config_file: str = None, **kwargs):
        """创建代理实例"""
        if agent_type not in self._agents:
            available = list(self._agents.keys())
            raise ValueError(f"未知的代理类型: {agent_type}。可用类型: {available}")
        
        agent_info = self._agents[agent_type]
        agent_class = agent_info['class']  # 这里是类对象
        
        # 创建实例
        try:
            return agent_class(config_file=config_file, **kwargs)
        except Exception as e:
            self.logger.error(f"创建 {agent_type} 代理失败: {e}")
            raise
    
    
    def list_agents(self):
        """列出所有代理"""
        return {
            name: {
                'description': info['metadata'].get('description', ''),
                'version': info['metadata'].get('version', ''),
                'capabilities': info['metadata'].get('capabilities', [])
            }
            for name, info in self._agents.items()
        }

## 创建全局注册表
registry = AgentRegistry()

## 装饰器函数

def register_agent(agent_type: str, description: str = "", version: str = "1.0.0", 
                   capabilities: list = None, config: dict = None):
    """
    代理注册装饰器
    
    Args:
        agent_type (str): 代理类型名称
        description (str): 代理描述
        version (str): 版本号
        capabilities (list): 代理能力列表
        config (dict): 代理特定配置
    """


    def decorator(agent_class): 
        # 获取代理配置
        agent_config = config or registry._agent_configs.get(agent_type, {})

        # 注册代理
        registry.register_agent(agent_type, agent_class, {
            'description': description,
            'version': version,
            'capabilities': capabilities,
            'config': agent_config
        })


        # 添加元数据到类
        agent_class._agent_type = agent_type
        agent_class._agent_capabilities = capabilities
        agent_class._agent_description = description
        agent_class._agent_version = version

        return agent_class
    return decorator



# 便捷函数 
def create_agent(agent_type: str, config_file: str = None, **kwargs):
    return registry.create_agent(agent_type, config_file, **kwargs) 

def list_available_agents():
    return registry.list_agents()


# 导出的接口

__all__ = [
    'BasicAgent',
    'create_agent',
    'list_available_agents',
    'register_agent'
]