# vclick智能点击命令使用指南

## 🖱️ vclick命令详细使用方法

### 1. 基本语法
```
vclick <元素描述>
```

### 2. 点击搜索框的各种方式

#### 方式一：通用描述
```bash
vclick 搜索框
vclick 搜索
vclick 输入框
```

#### 方式二：具体标识
```bash
vclick 百度一下
vclick search
vclick 请输入搜索关键词
```

#### 方式三：占位符文本
```bash
vclick 请输入搜索关键词  # 百度搜索框的占位符
vclick 搜索感兴趣的内容  # B站搜索框的占位符
```

### 3. 点击搜索结果的方式

#### 点击特定标题
```bash
vclick Python教程
vclick 机器学习入门
vclick 第一个搜索结果
```

#### 点击特定位置
```bash
vclick 第一条结果
vclick 第二个链接
vclick 第三个视频
```

### 4. 点击其他常见元素

#### 按钮类
```bash
vclick 登录
vclick 注册
vclick 确定
vclick 取消
vclick 提交
```

#### 导航类
```bash
vclick 首页
vclick 视频
vclick 直播
vclick 专栏
```

#### 链接类
```bash
vclick 更多
vclick 下一页
vclick 展开
```

### 5. 网站特定元素示例

#### 百度网站
```bash
vclick 百度一下     # 搜索按钮
vclick 新闻        # 导航栏
vclick 图片        # 导航栏
vclick 视频        # 导航栏
```

#### 哔哩哔哩
```bash
vclick 搜索        # 搜索图标
vclick 首页        # 导航
vclick 动画        # 分类
vclick 番剧        # 分类
```

#### 知乎
```bash
vclick 搜索框      # 搜索输入框
vclick 首页        # 导航
vclick 回答        # 内容类型
vclick 文章        # 内容类型
```

### 6. 高级使用技巧

#### 组合描述
```bash
vclick 搜索按钮
vclick 登录按钮
vclick 提交表单
vclick 关闭弹窗
```

#### 位置描述
```bash
vclick 页面顶部的搜索框
vclick 右上角的登录
vclick 左侧菜单的设置
vclick 底部的下一页
```

### 7. 增强功能命令

#### 专用搜索框点击
```bash
clicksearch        # 智能识别并点击当前页面的搜索框
```

#### 搜索结果点击
```bash
clickresult 第一个  # 点击第一个搜索结果
clickresult Python  # 点击包含"Python"的搜索结果
clickresult 第三条  # 点击第三条搜索结果
```

#### 获取页面建议
```bash
suggest           # 显示当前页面可点击的元素建议
```

### 8. 实际使用场景

#### 场景1：百度搜索
```bash
visit https://www.baidu.com
vclick 搜索框
# 然后可以输入搜索内容
vclick 百度一下
# 在搜索结果页
vclick 第一个结果
```

#### 场景2：B站视频搜索
```bash
visit https://www.bilibili.com
vclick 搜索
# 输入搜索内容后
vclick 第二个视频
```

#### 场景3：网站导航
```bash
# 在任意网站
vclick 首页
vclick 关于我们
vclick 联系我们
```

### 9. 使用注意事项

#### ✅ 推荐做法
- 使用清晰具体的描述
- 优先使用元素的文字内容
- 可以使用占位符文本
- 描述要符合网页实际显示内容
- 先用`vision`或`find`命令确认元素存在

#### ❌ 避免的做法
- 使用过于抽象的描述
- 使用技术性的CSS选择器
- 描述与页面内容不符
- 使用过长的句子描述

### 10. 故障排除

#### 如果点击失败
1. 先使用 `vision` 命令分析页面
2. 使用 `find <描述>` 确认元素存在
3. 使用 `suggest` 获取页面元素建议
4. 尝试更精确的描述
5. 检查元素是否可点击
6. 等待页面完全加载

#### 常见问题解决

**问题1**: "未找到指定元素"
```bash
# 解决方案：
vision              # 先分析页面
find 搜索框          # 确认元素存在
suggest             # 获取建议
vclick 更精确的描述  # 使用更准确的描述
```

**问题2**: "找到元素但点击失败"
```bash
# 可能原因：
# - 元素被遮挡
# - 元素不可点击
# - 页面还在加载
# 解决方案：等待页面加载完成后重试
```

**问题3**: "点击了错误的元素"
```bash
# 解决方案：使用更具体的描述
vclick 登录按钮     # 而不是 vclick 登录
vclick 搜索输入框   # 而不是 vclick 搜索
```

### 11. 最佳实践示例

#### 完整的搜索流程
```bash
# 1. 访问网站
visit https://www.baidu.com

# 2. 分析页面（可选）
vision

# 3. 点击搜索框
vclick 搜索框
# 或使用专用命令
clicksearch

# 4. 输入搜索内容（需要其他方式）
# 5. 点击搜索按钮
vclick 百度一下

# 6. 在结果页面点击结果
vclick 第一个结果
# 或
clickresult 第一个
```

#### 网站导航流程
```bash
# 1. 访问网站
visit https://www.bilibili.com

# 2. 获取可点击元素建议
suggest

# 3. 导航到不同分类
vclick 动画
vclick 番剧
vclick 国创
```

## 📝 vinput智能文本输入功能

### 基本语法
```
vinput <元素描述> <输入文本>
```

### 使用示例

#### 搜索相关
```bash
vinput 搜索框 Python教程
vinput 搜索 机器学习入门
vinput 请输入搜索关键词 人工智能
```

#### 登录相关
```bash
vinput 用户名 myusername
vinput 密码 mypassword
vinput 邮箱 test@example.com
vinput 手机号 13800138000
```

#### 表单填写
```bash
vinput 姓名 张三
vinput 地址 北京市朝阳区
vinput 备注 这是测试内容
vinput 评论 很好的产品
```

## 🚀 smartsearch一键搜索功能

### 基本语法
```
smartsearch <搜索关键词>
```

### 功能说明
smartsearch命令会自动执行完整的搜索流程：
1. 智能识别并点击搜索框
2. 输入指定的搜索关键词  
3. 自动提交搜索（按回车或点击搜索按钮）

### 使用示例
```bash
smartsearch Python教程
smartsearch 机器学习
smartsearch 北京天气
smartsearch 最新新闻
```

## 💡 inputhelp获取输入建议

### 基本语法
```
inputhelp
```

### 功能说明
inputhelp命令会分析当前页面，提供可用的输入框建议，包括：
- 输入框的占位符文本
- 输入框的标题或标签
- 建议的vinput命令格式



vclick命令使用以下策略进行智能点击：

1. **视觉分析**: 使用LLaVA模型分析页面截图
2. **文本匹配**: 多种文本匹配策略（精确、部分、包含）
3. **选择器匹配**: 基于元素类型的CSS选择器
4. **属性匹配**: title, aria-label, placeholder等属性
5. **组合匹配**: button:has-text(), a:has-text()等组合选择器
6. **网站特化**: 针对特定网站的优化选择器

### 13. 更新日志

**v2.0 增强版特性**:
- ✅ 6种点击策略
- ✅ 详细的执行日志
- ✅ 智能错误诊断
- ✅ 网站特化支持
- ✅ 专用命令集成
- ✅ 实时建议系统