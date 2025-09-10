# Deep Seek R1 8B 浏览器自动化项目

🤖 使用Deep Seek R1 8B模型和Playwright实现的智能浏览器自动化系统

## 📋 项目概述

本项目成功实现了以下功能：
- ✅ 集成Deep Seek R1 8B模型进行智能分析
- ✅ 自动化浏览器操作（搜索、访问网站等）
- ✅ 智能内容提取和分析
- ✅ 天气查询功能
- ✅ 交互式命令行界面

## 🚀 快速开始

### 前置条件

1. **确保Ollama服务运行**：
   ```bash
   ollama serve
   ```

2. **确认Deep Seek R1 8B模型已下载**：
   ```bash
   ollama list
   # 如果没有，请运行：
   ollama pull deepseek-r1:8b
   ```

3. **安装Python依赖**：
   ```bash
   pip install playwright ollama asyncio
   playwright install chromium
   ```

### 🎯 运行程序

#### 方法1: 运行最终完整版（推荐）
```bash
python deepseek_browser_final.py
```

#### 方法2: 运行直接实现版
```bash
python browser_automation_direct.py
```

### 📱 使用模式

#### 演示模式
- 自动运行预设的示例任务
- 包括：智能搜索、天气查询、网站分析

#### 交互模式
可用命令：
- `search <关键词>`: 智能搜索分析
- `weather <城市>`: 查询天气信息
- `visit <URL>`: 访问并分析网站
- `ask <问题>`: 基于当前页面回答问题
- `quit`: 退出程序

## 🛠️ 项目文件说明

### 核心文件

1. **[deepseek_browser_final.py](deepseek_browser_final.py)** - 🌟 最终完整版本
   - 功能最全面
   - 代码结构清晰
   - 错误处理完善
   - **推荐使用此版本**

2. **[browser_automation_direct.py](browser_automation_direct.py)** - 直接实现版本
   - 不依赖browser-use库
   - 使用Playwright + Ollama直接实现
   - 适合理解底层原理

### 其他文件

3. **[browser_automation.py](browser_automation.py)** - 原始browser-use版本（有兼容性问题）
4. **[simple_browser_bot.py](simple_browser_bot.py)** - 简化版本（有兼容性问题）
5. **[browser_automation_fixed.py](browser_automation_fixed.py)** - 修复尝试版本（有兼容性问题）

## ⚙️ 技术架构

### 核心组件
- **AI模型**: Deep Seek R1 8B (通过Ollama)
- **浏览器引擎**: Playwright (Chromium)
- **编程语言**: Python 3.8+
- **异步处理**: asyncio

### 工作流程
1. 启动浏览器实例
2. 根据用户指令执行浏览器操作
3. 提取页面内容
4. 使用AI模型分析内容
5. 返回智能化的结果

## 🎯 功能演示

### ✅ 成功案例

1. **智能搜索分析**
   - 搜索"Python机器学习入门"
   - AI自动分析搜索结果
   - 提供学习建议和资源推荐

2. **天气信息查询**
   - 查询北京天气
   - 提取当前温度、天气状况
   - 分析今明两天预报

3. **网站内容分析**
   - 访问python.org
   - 分析网站结构和内容
   - 提供专业的网站评估

## 🔧 配置说明

### Ollama配置
- 默认端口: 11434
- 模型名称: deepseek-r1:8b
- API地址: http://localhost:11434

### 浏览器配置
- 引擎: Chromium
- 视窗大小: 1920x1080
- 用户代理: Chrome 120+

## 🐛 故障排除

### 常见问题

1. **Ollama连接失败**
   ```bash
   # 检查服务状态
   ollama serve
   
   # 测试模型
   ollama run deepseek-r1:8b
   ```

2. **浏览器启动失败**
   ```bash
   # 重新安装浏览器
   playwright install chromium
   ```

3. **依赖包错误**
   ```bash
   # 重新安装依赖
   pip install -r requirements.txt
   ```

### 已知限制

- browser-use库与最新LangChain版本存在兼容性问题
- 某些网站可能有反爬虫机制
- 网络环境可能影响页面加载速度

## 📈 性能优化建议

1. **模型参数调优**
   - temperature: 0.7 (平衡创造性和准确性)
   - num_predict: 2048 (适中的输出长度)

2. **浏览器优化**
   - 使用headless模式提高速度
   - 适当的等待时间避免页面加载不完整

3. **网络优化**
   - 确保网络连接稳定
   - 考虑使用代理（如有需要）

## 🔒 安全注意事项

1. **数据安全**
   - 不在代码中硬编码敏感信息
   - 避免访问恶意网站

2. **使用规范**
   - 遵守网站的robots.txt
   - 合理控制访问频率
   - 尊重网站的使用条款

## 🌟 项目亮点

- ✅ **完全本地化**: 使用本地Ollama模型，数据不上传云端
- ✅ **高度智能化**: AI驱动的内容分析和理解
- ✅ **易于扩展**: 模块化设计，便于添加新功能
- ✅ **用户友好**: 简洁的命令行界面
- ✅ **实用性强**: 支持搜索、天气、网站分析等常用功能

## 📞 技术支持

如遇到问题：
1. 检查Ollama服务状态
2. 确认模型已正确下载
3. 验证网络连接
4. 查看错误日志信息

## 🎉 总结

本项目成功实现了使用Deep Seek R1 8B模型进行浏览器自动化操作的目标。通过Playwright和Ollama的结合，我们创建了一个强大、智能且易用的浏览器自动化系统。

**推荐使用 `deepseek_browser_final.py` 作为主要版本，它提供了最完整和稳定的功能实现。**