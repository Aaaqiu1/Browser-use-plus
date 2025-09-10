# Gemma3 4B 浏览器AI - 视觉功能指南

## 🎯 视觉功能概述

视觉功能为Gemma3 4B浏览器AI添加了"看见"网页的能力，通过截图分析实现更智能的浏览器自动化。

## 🚀 快速开始

### 1. 安装依赖

```bash
# 运行自动安装脚本
python install_vision.py

# 或手动安装
pip install Pillow opencv-python numpy
pip install ollama playwright
playwright install chromium
```

### 2. 安装AI模型

```bash
# 启动Ollama服务
ollama serve

# 安装文本模型
ollama pull gemma3:4b

# 安装视觉模型（必需）
ollama pull llava
```

### 3. 运行视觉版本

```bash
# 完整视觉功能版本
python deepseek_browser_vision.py

# 基础版本（包含截图功能）
python deepseek_browser_final.py
```

## ✨ 主要功能

### 1. 页面截图分析
- **功能**: 捕获当前页面截图并进行AI分析
- **命令**: `vision` 或 `screenshot`
- **应用**: 理解页面布局、识别关键信息

```python
# 捕获截图
await ai_browser.capture_screenshot()

# 视觉分析页面
analysis = await ai_browser.analyze_page_visually()
print(analysis)
```

### 2. 智能元素识别
- **功能**: 通过描述找到页面元素
- **命令**: `find <元素描述>`
- **应用**: 无需CSS选择器即可定位元素

```python
# 找到搜索框
result = await ai_browser.find_elements_visually("搜索框")

# 找到登录按钮
result = await ai_browser.find_elements_visually("登录按钮")
```

### 3. 视觉操作指导
- **功能**: 基于当前页面提供操作建议
- **命令**: `guide <任务描述>`
- **应用**: 获取完成特定任务的步骤指导

```python
# 获取登录指导
guidance = await ai_browser.get_operation_guidance("如何登录这个网站")

# 获取购物指导
guidance = await ai_browser.get_operation_guidance("如何购买商品")
```

### 4. 智能点击
- **功能**: 通过自然语言描述点击元素
- **命令**: `vclick <元素描述>`
- **应用**: 无需技术知识即可操作页面

```python
# 点击搜索按钮
result = await ai_browser.smart_click_by_description("搜索按钮")

# 点击第一个商品链接
result = await ai_browser.smart_click_by_description("第一个商品")
```

### 5. 视觉搜索分析
- **功能**: 执行搜索并视觉分析结果
- **命令**: `vsearch <关键词>`
- **应用**: 深度理解搜索结果页面

```python
# 视觉搜索分析
result = await ai_browser.visual_search_and_analysis("Python教程")
```

## 🎮 交互命令

### 基础命令
- `visit <URL>` - 访问网站
- `screenshot` - 保存当前页面截图
- `vision` - 分析当前页面

### 视觉命令
- `find <描述>` - 找到页面元素
- `guide <任务>` - 获取操作指导
- `vclick <描述>` - 智能点击元素
- `vsearch <关键词>` - 视觉搜索分析

### 使用示例

```bash
🤖 请输入命令: visit https://www.baidu.com
🤖 请输入命令: vision
🤖 请输入命令: find 搜索框
🤖 请输入命令: vclick 搜索框
🤖 请输入命令: guide 如何搜索天气信息
```

## 🔧 配置说明

### 模型配置
```python
class Gemma3BrowserVisionAI:
    def __init__(self):
        self.model_name = "gemma2:4b"     # 文本模型
        self.vision_model = "llava:latest"      # 视觉模型
```

### 截图配置
```python
# 全页面截图
screenshot = await self.page.screenshot(full_page=True, type='png')

# 可视区域截图
screenshot = await self.page.screenshot(full_page=False, type='png')
```

## 🎯 实际应用场景

### 1. 网站测试
```python
# 分析页面布局
await ai_browser.analyze_page_visually()

# 检查特定元素
await ai_browser.find_elements_visually("提交按钮")
```

### 2. 数据抓取
```python
# 识别数据表格
await ai_browser.find_elements_visually("价格表格")

# 获取操作指导
await ai_browser.get_operation_guidance("如何下载数据")
```

### 3. 用户界面分析
```python
# 分析用户体验
await ai_browser.analyze_page_visually()

# 识别交互元素
await ai_browser.find_elements_visually("所有可点击的按钮")
```

### 4. 自动化任务
```python
# 智能表单填写
await ai_browser.get_operation_guidance("如何填写注册表单")

# 智能导航
await ai_browser.smart_click_by_description("导航到设置页面")
```

## 🛠️ 技术原理

### 视觉处理流程
1. **页面截图**: 使用Playwright捕获高质量截图
2. **图像编码**: 转换为base64格式传输
3. **AI分析**: LLaVA模型进行多模态理解
4. **结果融合**: 结合文本和视觉信息

### 模型协作
- **DeepSeek R1 8B**: 处理文本理解和逻辑推理
- **LLaVA**: 处理图像识别和视觉理解
- **协同工作**: 文本+视觉双重验证

## 🔍 故障排除

### 常见问题

1. **"视觉模型未安装"**
   ```bash
   ollama pull llava
   ```

2. **"截图失败"**
   - 检查浏览器是否正常启动
   - 确认页面已完全加载

3. **"元素识别不准确"**
   - 尝试更具体的描述
   - 使用不同的元素特征描述

4. **"AI响应慢"**
   - 视觉模型需要更多计算资源
   - 考虑使用更小的截图区域

### 性能优化

```python
# 优化截图大小
screenshot = await self.page.screenshot(
    clip={'x': 0, 'y': 0, 'width': 1024, 'height': 768}
)

# 优化AI参数
options = {
    'temperature': 0.1,  # 更确定的输出
    'num_predict': 1024  # 限制输出长度
}
```

## 🌟 高级功能

### 1. 批量页面分析
```python
async def analyze_multiple_pages(urls):
    for url in urls:
        await ai_browser.simple_visit(url)
        analysis = await ai_browser.analyze_page_visually()
        print(f"{url}: {analysis}")
```

### 2. 自定义视觉Prompt
```python
custom_prompt = """
请专门分析这个页面的：
1. 表单元素
2. 错误信息
3. 验证提示
并提供填写建议。
"""
result = await ai_browser.call_vision_ai(screenshot, custom_prompt)
```

### 3. 智能等待
```python
async def wait_for_visual_change():
    before = await ai_browser.capture_screenshot()
    # 执行某个操作
    await ai_browser.smart_click_by_description("提交按钮")
    # 等待并检查变化
    await asyncio.sleep(2)
    after = await ai_browser.capture_screenshot()
    # 比较截图或分析变化
```

## 📝 更新日志

### v1.0.0 - 视觉功能首发
- ✅ 基础截图功能
- ✅ LLaVA视觉模型集成
- ✅ 智能元素识别
- ✅ 视觉操作指导
- ✅ 交互式命令界面

### 计划功能
- 🔄 OCR文字识别
- 🔄 图像比较分析
- 🔄 自动化测试报告
- 🔄 视觉回归测试

## 🤝 贡献

欢迎提交Issue和Pull Request来改进视觉功能！

## 📄 许可证

本项目遵循原项目许可证。