# Utils 工具包

这是一个公用的工具包，提供各种可复用的工具函数和类，供 Agents 和其他模块使用。

## 目录结构

```
utils/
├── __init__.py          # 包初始化文件
├── api/                 # API 相关工具
│   ├── __init__.py
│   └── client.py        # API 客户端
├── image/               # 图片处理工具
│   ├── __init__.py
│   └── processor.py     # 图片处理器
├── config/              # 配置管理工具
│   ├── __init__.py
│   └── manager.py       # 配置管理器
├── logging/             # 日志工具
│   ├── __init__.py
│   └── logger.py        # 日志管理器
└── README.md            # 说明文档
```

## 使用方法

### 1. API 客户端 (APIClient)

```python
from utils import APIClient

# 创建 API 客户端
client = APIClient(
    api_key="your-api-key",
    base_url="https://api.example.com/v1/chat/completions",
    model="gemini-2.5-pro"
)

# 构建消息
messages = [
    client.build_text_message("你好，请介绍一下自己")
]

# 调用 API
response = client.call_chat_api(messages, stream=False)
print(response)
```

### 2. 图片处理器 (ImageProcessor)

```python
from utils import ImageProcessor

# 编码图片为 base64
image_data = ImageProcessor.encode_image_to_base64("path/to/image.jpg")

# 调整图片大小
ImageProcessor.resize_image("input.jpg", max_size=(512, 512), output_path="output.jpg")

# 获取图片信息
info = ImageProcessor.get_image_info("image.jpg")
print(f"图片尺寸: {info['size']}")

# 转换图片格式
ImageProcessor.convert_format("input.png", "JPEG", "output.jpg")
```

### 3. 配置管理器 (ConfigManager)

```python
from utils import ConfigManager

# 创建配置管理器
config = ConfigManager("config.json")

# 获取配置
api_key = config.get("api.key")
model = config.get("api.model", "default-model")

# 设置配置
config.set("api.timeout", 60)
config.save_config()

# 批量更新
config.update({
    "api.model": "new-model",
    "logging.level": "DEBUG"
})
```

### 4. 日志管理器 (Logger)

```python
from utils import Logger

# 创建日志器
logger = Logger("my_app", "logs/app.log")

# 记录日志
logger.info("应用启动")
logger.error("发生错误")
logger.log_api_call("POST", "https://api.example.com", 200, 1.5)

# 记录图片处理
logger.log_image_processing("resize", "image.jpg", True, "调整到 512x512")
```

## 在 Agents 中使用

```python
from utils import APIClient, ImageProcessor, ConfigManager, Logger

class MyAgent:
    def __init__(self):
        # 加载配置
        self.config = ConfigManager()
        
        # 创建 API 客户端
        api_config = self.config.get_api_config()
        self.api_client = APIClient(
            api_key=api_config["key"],
            base_url=api_config["base_url"],
            model=api_config["model"]
        )
        
        # 创建日志器
        self.logger = Logger("MyAgent")
    
    def process_with_image(self, text, image_path):
        # 处理图片
        image_data = ImageProcessor.encode_image_to_base64(image_path)
        
        # 构建多模态消息
        message = self.api_client.build_multimodal_message(text, image_data)
        
        # 调用 API
        response = self.api_client.call_chat_api([message])
        
        # 记录日志
        self.logger.log_api_call("POST", self.api_client.base_url)
        
        return response
```

## 配置说明

工具包使用 `config.json` 文件进行配置，包含以下部分：

- `api`: API 相关配置
- `image`: 图片处理配置
- `logging`: 日志配置
- `cache`: 缓存配置

## 依赖包

确保安装以下依赖：

```bash
pip install requests pillow
```

## 扩展

可以根据需要添加更多工具模块：

- `utils/cache/`: 缓存工具
- `utils/database/`: 数据库工具
- `utils/validation/`: 数据验证工具
- `utils/encryption/`: 加密工具
