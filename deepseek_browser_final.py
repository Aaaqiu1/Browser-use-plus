"""
Gemma3 4B 浏览器自动化 - 最终完整版本
结合Playwright和Ollama实现智能浏览器控制
"""

import asyncio
import json
import logging
from playwright.async_api import async_playwright
import ollama
from typing import Optional, List, Dict
import time
import base64

# 设置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class Gemma3BrowserAI:
    """Gemma3 4B 浏览器AI助手"""
    
    def __init__(self):
        """初始化浏览器AI助手"""
        self.page = None
        self.browser = None
        self.context = None
        self.playwright = None
        self.model_name = "gemma3:4b"
        self.vision_model = "llava:latest"  # 视觉模型
        
        # 检查模型是否可用
        self._check_model()
        
    def _check_model(self):
        """检查Ollama模型是否可用"""
        try:
            models = ollama.list()
            model_names = [model.model for model in models.models]
            if self.model_name not in model_names:
                logger.warning(f"模型 {self.model_name} 未找到，可用模型: {model_names}")
                logger.info("请运行: ollama pull gemma3:4b")
            
            # 检查视觉模型
            if self.vision_model not in model_names:
                logger.info(f"视觉模型 {self.vision_model} 未找到，如需视觉功能请运行: ollama pull llava")
        except Exception as e:
            logger.error(f"无法连接到Ollama: {e}")
            logger.info("请确保Ollama服务正在运行: ollama serve")
    
    async def start_browser(self, headless: bool = False, use_system_browser: bool = True):
        """启动浏览器"""
        try:
            self.playwright = await async_playwright().start()
            
            if use_system_browser:
                # 使用系统安装的Chrome浏览器
                chrome_path = self._get_chrome_path()
                if chrome_path:
                    logger.info(f"找到Chrome浏览器: {chrome_path}")
                    self.browser = await self.playwright.chromium.launch(
                        executable_path=chrome_path,
                        headless=headless,
                        args=[
                            '--no-sandbox',
                            '--disable-dev-shm-usage',
                            '--disable-blink-features=AutomationControlled',
                            '--disable-web-security',
                            '--disable-features=VizDisplayCompositor',
                            '--disable-background-timer-throttling',
                            '--disable-backgrounding-occluded-windows',
                            '--disable-renderer-backgrounding',
                            '--force-device-scale-factor=1',
                            '--ignore-certificate-errors',
                            '--ignore-ssl-errors',
                            '--allow-running-insecure-content',
                            '--no-first-run',
                            '--no-default-browser-check',
                            '--disable-infobars',
                            '--disable-extensions-except',
                            '--disable-plugins-discovery',
                            '--disable-automation',
                            '--exclude-switches="enable-automation"',
                            '--disable-default-apps',
                            '--disable-component-extensions-with-background-pages',
                            '--disable-background-networking',
                            '--disable-component-update',
                            '--disable-client-side-phishing-detection',
                            '--disable-sync',
                            '--metrics-recording-only',
                            '--no-report-upload',
                            '--hide-scrollbars',
                            '--mute-audio',
                            '--no-crash-upload',
                            '--disable-in-process-stack-traces',
                            '--disable-logging',
                            '--disable-gpu-logging',
                            '--silent'
                        ]
                    )
                else:
                    logger.warning("未找到Chrome浏览器，使用Playwright内置Chromium")
                    self.browser = await self.playwright.chromium.launch(
                        headless=headless,
                        args=[
                            '--no-sandbox',
                            '--disable-dev-shm-usage',
                            '--disable-blink-features=AutomationControlled',
                            '--disable-web-security'
                        ]
                    )
            else:
                # 使用Playwright内置Chromium
                self.browser = await self.playwright.chromium.launch(
                    headless=headless,
                    args=[
                        '--no-sandbox',
                        '--disable-dev-shm-usage',
                        '--disable-blink-features=AutomationControlled',
                        '--disable-web-security'
                    ]
                )
            
            # 创建浏览器上下文
            self.context = await self.browser.new_context(
                viewport={'width': 1920, 'height': 1080},
                user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36',
                extra_http_headers={
                    'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
                    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8',
                    'Accept-Encoding': 'gzip, deflate, br',
                    'Connection': 'keep-alive',
                    'Upgrade-Insecure-Requests': '1',
                    'Sec-Fetch-Dest': 'document',
                    'Sec-Fetch-Mode': 'navigate',
                    'Sec-Fetch-Site': 'none',
                    'Sec-Fetch-User': '?1',
                    'Cache-Control': 'max-age=0'
                }
            )
            
            # 创建新页面
            self.page = await self.context.new_page()
            
            logger.info("浏览器启动成功")
            return True
            
        except Exception as e:
            logger.error(f"启动浏览器失败: {e}")
            return False
    
    def _get_chrome_path(self):
        """获取系统Chrome浏览器路径"""
        import platform
        import os
        import subprocess
        
        system = platform.system()
        
        if system == "Windows":
            # Windows系统中的Chrome路径
            possible_paths = [
                r"C:\Program Files\Google\Chrome\Application\chrome.exe",
                r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
                os.path.expanduser(r"~\AppData\Local\Google\Chrome\Application\chrome.exe")
            ]
            
            for path in possible_paths:
                if os.path.exists(path):
                    return path
                    
            # 尝试从注册表获取
            try:
                import winreg
                key = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\chrome.exe")
                chrome_path = winreg.QueryValue(key, None)
                winreg.CloseKey(key)
                if os.path.exists(chrome_path):
                    return chrome_path
            except:
                pass
                
        elif system == "Darwin":
            # macOS
            possible_paths = [
                "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
                "/System/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
            ]
            
            for path in possible_paths:
                if os.path.exists(path):
                    return path
                    
        elif system == "Linux":
            # Linux
            possible_paths = [
                "/usr/bin/google-chrome",
                "/usr/bin/google-chrome-stable",
                "/usr/bin/chromium-browser",
                "/snap/bin/chromium"
            ]
            
            for path in possible_paths:
                if os.path.exists(path):
                    return path
                    
            # 尝试使用which命令
            try:
                result = subprocess.run(['which', 'google-chrome'], capture_output=True, text=True)
                if result.returncode == 0:
                    return result.stdout.strip()
            except:
                pass
        
        return None
    
    async def close_browser(self):
        """关闭浏览器"""
        try:
            if self.page:
                await self.page.close()
            if self.context:
                await self.context.close()
            if self.browser:
                await self.browser.close()
            if self.playwright:
                await self.playwright.stop()
            logger.info("浏览器已关闭")
        except Exception as e:
            logger.error(f"关闭浏览器时出错: {e}")
    
    def call_ai(self, prompt: str, system_prompt: str = None, structured: bool = False) -> str:
        """调用Gemma3 4B模型"""
        try:
            messages = []
            if system_prompt:
                messages.append({'role': 'system', 'content': system_prompt})
            messages.append({'role': 'user', 'content': prompt})
            
            # 根据是否需要结构化输出调整参数
            if structured:
                options = {
                    'temperature': 0.0,  # 零温度，完全确定性
                    'num_predict': 1500,  # 增加输出长度确保完整JSON
                    'top_p': 0.1,
                    'stop': ['<think>', '</think>', '\n\n\n', 'Note:', '注意:', 'Explanation:', '说明:', '思考:']  # 强制停止词
                }
            else:
                options = {
                    'temperature': 0.7,
                    'num_predict': 2048,
                    'top_p': 0.9
                }
            
            response = ollama.chat(
                model=self.model_name,
                messages=messages,
                options=options
            )
            return response['message']['content']
        except Exception as e:
            logger.error(f"调用AI模型失败: {e}")
            return f"AI调用失败: {e}"
    
    async def capture_screenshot(self, filename: str = None) -> str:
        """捕获页面截图"""
        try:
            if not self.page:
                return "浏览器未启动"
            
            if not filename:
                import datetime
                timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"screenshot_{timestamp}.png"
            
            await self.page.screenshot(path=filename, full_page=True)
            logger.info(f"截图已保存: {filename}")
            return f"✅ 截图已保存: {filename}"
            
        except Exception as e:
            logger.error(f"截图失败: {e}")
            return f"截图失败: {e}"
    
    def has_vision_model(self) -> bool:
        """检查是否有视觉模型"""
        try:
            models = ollama.list()
            model_names = [model.model for model in models.models]
            return self.vision_model in model_names
        except:
            return False
    
    def call_vision_ai(self, image_path: str, prompt: str) -> str:
        """调用视觉AI分析图像（如果可用）"""
        try:
            if not self.has_vision_model():
                return "视觉模型未安装，请运行: ollama pull llava"
            
            # 读取图像并转换为base64
            with open(image_path, 'rb') as f:
                image_data = f.read()
            image_b64 = base64.b64encode(image_data).decode('utf-8')
            
            response = ollama.chat(
                model=self.vision_model,
                messages=[{
                    'role': 'user',
                    'content': prompt,
                    'images': [image_b64]
                }],
                options={
                    'temperature': 0.3,
                    'num_predict': 2048
                }
            )
            return response['message']['content']
            
        except Exception as e:
            logger.error(f"视觉AI调用失败: {e}")
            return f"视觉分析失败: {e}"
    
    async def get_page_content(self) -> Dict[str, str]:
        """获取当前页面信息"""
        try:
            if not self.page:
                return {"error": "浏览器未启动"}
                
            title = await self.page.title()
            url = self.page.url
            
            # 获取页面主要文本内容
            content = await self.page.evaluate("""
                () => {
                    // 移除脚本和样式标签
                    const scripts = document.querySelectorAll('script, style');
                    scripts.forEach(s => s.remove());
                    
                    // 获取主要内容
                    const main = document.querySelector('main, .main, #main, .content, #content') || document.body;
                    const text = main.innerText || main.textContent || '';
                    
                    return text.substring(0, 2000); // 限制长度
                }
            """)
            
            return {
                "title": title,
                "url": url,
                "content": content.strip()
            }
            
        except Exception as e:
            logger.error(f"获取页面信息失败: {e}")
            return {"error": f"获取页面信息失败: {e}"}
    
    async def simple_search(self, query: str) -> None:
        """简单搜索功能，只在浏览器中显示结果"""
        try:
            if not self.page:
                await self.start_browser()
            
            # 直接访问百度搜索结果页
            search_url = f"https://www.baidu.com/s?wd={query}"
            
            logger.info(f"正在搜索: {query}")
            await self.page.goto(search_url)
            await self.page.wait_for_load_state('networkidle')
            await asyncio.sleep(2)
            
        except Exception as e:
            logger.error(f"搜索失败: {e}")

    async def smart_search(self, query: str, site: str = "baidu") -> str:
        """智能搜索并分析结果"""
        try:
            if not self.page:
                await self.start_browser()
            
            # 根据站点选择搜索URL
            if site == "baidu":
                search_url = f"https://www.baidu.com/s?wd={query}"
            elif site == "google":
                search_url = f"https://www.google.com/search?q={query}"
            else:
                search_url = f"https://www.baidu.com/s?wd={query}"
            
            logger.info(f"正在搜索: {query}")
            await self.page.goto(search_url)
            await self.page.wait_for_load_state('networkidle')
            await asyncio.sleep(3)
            
            # 获取页面内容
            page_info = await self.get_page_content()
            
            # 使用AI分析搜索结果
            system_prompt = "你是一个专业的信息分析助手，擅长从搜索结果中提取和总结关键信息。"
            analysis_prompt = f"""
            请分析以下关于"{query}"的搜索结果页面内容，并提供一个简洁明了的总结：
            
            页面标题: {page_info.get('title', '')}
            页面内容: {page_info.get('content', '')}
            
            请提供：
            1. 主要信息摘要（3-5个要点）
            2. 关键发现或重要信息
            3. 相关建议或后续行动（如果适用）
            
            请用清晰简洁的中文回答：
            """
            
            analysis = self.call_ai(analysis_prompt, system_prompt)
            return analysis
            
        except Exception as e:
            logger.error(f"智能搜索失败: {e}")
            return f"搜索失败: {e}"
    
    async def get_weather_info(self, city: str = "北京") -> str:
        """获取天气信息"""
        try:
            query = f"{city}天气预报"
            weather_url = f"https://www.baidu.com/s?wd={query}"
            
            logger.info(f"正在查询{city}天气")
            await self.page.goto(weather_url)
            await self.page.wait_for_load_state('networkidle')
            await asyncio.sleep(3)
            
            page_info = await self.get_page_content()
            
            system_prompt = "你是一个专业的天气信息助手，擅长从搜索结果中提取准确的天气数据。"
            weather_prompt = f"""
            请从以下网页内容中提取{city}的天气信息：
            
            页面内容: {page_info.get('content', '')}
            
            请提取并整理：
            1. 当前温度和天气状况
            2. 今天的天气预报（最高/最低温度）
            3. 明天的天气预报
            4. 空气质量情况（如果有）
            5. 风力风向信息（如果有）
            
            请用清晰易懂的中文格式回答：
            """
            
            weather_analysis = self.call_ai(weather_prompt, system_prompt)
            return weather_analysis
            
        except Exception as e:
            logger.error(f"获取天气信息失败: {e}")
            return f"天气查询失败: {e}"
    
    async def simple_visit(self, url: str) -> None:
        """简单访问网站功能，只在浏览器中显示页面"""
        try:
            if not self.page:
                await self.start_browser()
            
            logger.info(f"正在访问: {url}")
            await self.page.goto(url)
            await self.page.wait_for_load_state('networkidle')
            #await asyncio.sleep(2)
            
        except Exception as e:
            logger.error(f"访问网站失败: {e}")
    
    async def analyze_current_page(self) -> str:
        """分析当前页面内容"""
        try:
            if not self.page:
                return "浏览器未启动，请先访问网站"
            
            page_info = await self.get_page_content()
            
            system_prompt = "你是一个专业的网页内容分析师，擅长总结和分析网页信息。"
            analysis_prompt = f"""
            请分析以下网页内容：
            
            网页标题: {page_info.get('title', '')}
            网页URL: {page_info.get('url', '')}
            网页内容: {page_info.get('content', '')}
            
            请提供：
            1. 网页主题和核心内容总结
            2. 关键信息要点（3-5个）
            3. 网页类型和用途分析
            4. 有价值的信息或见解
            
            请用中文回答：
            """
            
            analysis = self.call_ai(analysis_prompt, system_prompt)
            return analysis
            
        except Exception as e:
            logger.error(f"分析页面失败: {e}")
            return f"页面分析失败: {e}"

    async def visit_website(self, url: str) -> str:
        """访问指定网站并分析内容"""
        try:
            if not self.page:
                await self.start_browser()
            
            logger.info(f"正在访问: {url}")
            await self.page.goto(url)
            await self.page.wait_for_load_state('networkidle')
            await asyncio.sleep(2)
            
            page_info = await self.get_page_content()
            
            system_prompt = "你是一个专业的网页内容分析师，擅长总结和分析网页信息。"
            analysis_prompt = f"""
            请分析以下网页内容：
            
            网页标题: {page_info.get('title', '')}
            网页URL: {page_info.get('url', '')}
            网页内容: {page_info.get('content', '')}
            
            请提供：
            1. 网页主题和核心内容总结
            2. 关键信息要点（3-5个）
            3. 网页类型和用途分析
            4. 有价值的信息或见解
            
            请用中文回答：
            """
            
            analysis = self.call_ai(analysis_prompt, system_prompt)
            return analysis
            
        except Exception as e:
            logger.error(f"访问网站失败: {e}")
            return f"网站访问失败: {e}"
    
    async def execute_natural_language_automation(self, instructions: str) -> str:
        """执行自然语言描述的浏览器自动化操作"""
        try:
            if not self.page:
                await self.start_browser()
            
            logger.info(f"开始执行自然语言指令: {instructions}")
            
            # 使用AI解析指令并生成操作步骤
            system_prompt = """你是一个JSON API。你只能返回JSON格式的数据。禁止使用<think>标签。禁止添加任何解释。"""
            
            analysis_prompt = f"""
{{
  "steps": [
    {{
      "action": "goto",
      "target": "https://www.bilibili.com",
      "content": "https://www.bilibili.com",
      "wait": 3,
      "description": "访问bilibili网站"
    }},
    {{
      "action": "find_and_fill",
      "target": ".nav-search-input",
      "content": "一米八的坤",
      "wait": 2,
      "description": "在搜索框输入关键词"
    }},
    {{
      "action": "find_and_click",
      "target": ".nav-search-btn",
      "content": "",
      "wait": 3,
      "description": "点击搜索按钮"
    }},
    {{
      "action": "click_nth",
      "target": ".video-item",
      "content": "2",
      "wait": 2,
      "description": "点击第二个视频"
    }},
    {{
      "action": "custom_wait",
      "target": "",
      "content": "5",
      "wait": 5,
      "description": "等待视频播放5秒"
    }}
  ]
}}
            """
            
            # 获取AI解析结果
            ai_response = self.call_ai(analysis_prompt, system_prompt, structured=True)
            logger.info(f"AI响应长度: {len(ai_response)}")
            logger.info(f"AI完整响应: {ai_response}")
            
            # 解析JSON结果
            try:
                # 清理响应文本，移除markdown标记和额外内容
                clean_response = ai_response.strip()
                
                # 特别处理DeepSeek R1的<think>标签
                if '<think>' in clean_response:
                    # 找到</think>后的内容
                    think_end = clean_response.find('</think>')
                    if think_end != -1:
                        clean_response = clean_response[think_end + 8:].strip()
                
                # 如果响应包含```json标记，提取其中的JSON部分
                if '```json' in clean_response:
                    start = clean_response.find('```json') + 7
                    end = clean_response.find('```', start)
                    if end != -1:
                        clean_response = clean_response[start:end].strip()
                elif '```' in clean_response:
                    start = clean_response.find('```') + 3
                    end = clean_response.find('```', start)
                    if end != -1:
                        clean_response = clean_response[start:end].strip()
                
                # 提取JSON部分 - 使用更简单的匹配
                import re
                # 尝试直接解析整个响应
                if clean_response.startswith('{') and clean_response.endswith('}'):
                    json_str = clean_response
                else:
                    # 尝试找到JSON结构
                    json_match = re.search(r'\{[^\{]*"steps"[^\}]*\}', clean_response, re.DOTALL)
                    if json_match:
                        json_str = json_match.group()
                    else:
                        logger.error(f"无法从响应中提取JSON: {clean_response[:100]}...")
                        # 作为最后的备用方案，使用硬编码的JSON
                        logger.info("使用硬编码的基本操作步骤")
                        # 提取搜索关键词
                        search_keyword = "一米八的坤"  # 默认值
                        if "搜索" in instructions:
                            import re
                            match = re.search(r'“([^"]+)”|「([^」]+)」|"([^"]+)"', instructions)
                            if match:
                                search_keyword = match.group(1) or match.group(2) or match.group(3)
                        
                        json_str = '{{\n' + \
                                   '  "steps": [\n' + \
                                   '    {{\n' + \
                                   '      "action": "goto",\n' + \
                                   '      "target": "https://www.bilibili.com",\n' + \
                                   '      "content": "https://www.bilibili.com",\n' + \
                                   '      "wait": 3,\n' + \
                                   '      "description": "访问bilibili网站"\n' + \
                                   '    }},\n' + \
                                   '    {{\n' + \
                                   '      "action": "find_and_fill",\n' + \
                                   '      "target": ".nav-search-input",\n' + \
                                   f'      "content": "{search_keyword}",\n' + \
                                   '      "wait": 2,\n' + \
                                   '      "description": "在搜索框输入关键词"\n' + \
                                   '    }},\n' + \
                                   '    {{\n' + \
                                   '      "action": "find_and_click",\n' + \
                                   '      "target": ".nav-search-btn",\n' + \
                                   '      "content": "",\n' + \
                                   '      "wait": 3,\n' + \
                                   '      "description": "点击搜索按钮"\n' + \
                                   '    }}'
                        
                        # 如果指令中包含视频相关操作，添加相应步骤
                        if "视频" in instructions:
                            json_str += ',\n' + \
                                        '    {{\n' + \
                                        '      "action": "click_nth",\n' + \
                                        '      "target": ".video-item",\n' + \
                                        '      "content": "2",\n' + \
                                        '      "wait": 2,\n' + \
                                        '      "description": "点击第二个视频"\n' + \
                                        '    }}'
                        
                        if "播放" in instructions:
                            # 提取播放时间
                            play_time = "5"
                            time_match = re.search(r'(\d+)s|播放(\d+)', instructions)
                            if time_match:
                                play_time = time_match.group(1) or time_match.group(2)
                            
                            json_str += ',\n' + \
                                        '    {{\n' + \
                                        '      "action": "custom_wait",\n' + \
                                        '      "target": "",\n' + \
                                        f'      "content": "{play_time}",\n' + \
                                        f'      "wait": {play_time},\n' + \
                                        f'      "description": "等待视频播放{play_time}秒"\n' + \
                                        '    }}'
                        
                        json_str += '\n  ]\n}'
                        
                        logger.info(f"生成的备用JSON: {json_str[:200]}...")
                
                logger.info(f"准备解析的JSON: {json_str[:200]}...")
                steps_data = json.loads(json_str)
            except Exception as e:
                logger.error(f"JSON解析失败: {e}")
                return f"指令解析失败: {e}\n\n请尝试使用更简单的指令，比如：'auto 访问bilibili网站'"
            
            # 执行操作步骤
            execution_log = []
            
            for i, step in enumerate(steps_data.get('steps', []), 1):
                try:
                    action = step.get('action')
                    target = step.get('target')
                    content = step.get('content')
                    wait_time = step.get('wait', 2)
                    description = step.get('description', f'步骤{i}')
                    
                    logger.info(f"步骤{i}: {description}")
                    execution_log.append(f"步骤{i}: {description}")
                    
                    if action == "goto":
                        await self.page.goto(content)
                        await self.page.wait_for_load_state('networkidle')
                        
                    elif action == "wait":
                        await asyncio.sleep(wait_time)
                        
                    elif action == "find_and_fill":
                        # 查找输入框并输入内容
                        input_selectors = [target, 'input[type="text"]', 'input[type="search"]', '.search-input', '#search']
                        input_found = False
                        
                        for selector in input_selectors:
                            try:
                                element = await self.page.wait_for_selector(selector, timeout=5000)
                                if element:
                                    await element.fill(content)
                                    input_found = True
                                    break
                            except:
                                continue
                        
                        if not input_found:
                            execution_log.append(f"  ⚠️  未找到输入框")
                            
                    elif action == "find_and_click":
                        # 查找并点击元素
                        click_selectors = [target, f'text={content}', f'[title*="{content}"]', f'[aria-label*="{content}"]']
                        click_found = False
                        
                        for selector in click_selectors:
                            try:
                                element = await self.page.wait_for_selector(selector, timeout=5000)
                                if element:
                                    await element.click()
                                    click_found = True
                                    break
                            except:
                                continue
                        
                        if not click_found:
                            execution_log.append(f"  ⚠️  未找到点击元素")
                            
                    elif action == "click_nth":
                        # 点击第n个元素
                        try:
                            nth = int(content) - 1  # 转换为0基索引
                            elements = await self.page.query_selector_all(target)
                            if nth < len(elements):
                                await elements[nth].click()
                            else:
                                execution_log.append(f"  ⚠️  未找到第{content}个元素")
                        except Exception as e:
                            execution_log.append(f"  ⚠️  点击第{content}个元素失败: {e}")
                            
                    elif action == "play_video":
                        # 播放视频
                        try:
                            play_time = int(content)
                            # 尝试点击播放按钮
                            video_selectors = ['video', '.video-player', '.player-video', '[class*="video"]']
                            for selector in video_selectors:
                                try:
                                    video = await self.page.wait_for_selector(selector, timeout=3000)
                                    if video:
                                        await video.click()  # 点击播放
                                        break
                                except:
                                    continue
                            
                            # 等待指定时间
                            await asyncio.sleep(play_time)
                            execution_log.append(f"  ✅ 视频已播放{play_time}秒")
                        except Exception as e:
                            execution_log.append(f"  ⚠️  视频播放失败: {e}")
                            
                    elif action == "custom_wait":
                        await asyncio.sleep(wait_time)
                        
                    # 每个步骤后等待
                    if wait_time > 0:
                        await asyncio.sleep(wait_time)
                        
                except Exception as e:
                    error_msg = f"  ❌ 步骤{i}执行失败: {e}"
                    logger.error(error_msg)
                    execution_log.append(error_msg)
                    continue
            
            execution_summary = "\n".join(execution_log)
            logger.info("自动化操作完成")
            
            return f"🤖 自动化操作执行完成！\n\n执行日志：\n{execution_summary}"
            
        except Exception as e:
            logger.error(f"执行自然语言指令失败: {e}")
            return f"自动化操作失败: {e}"

    async def click_and_fill(self, selector: str = None, text: str = None, click_type: str = "input") -> str:
        """点击并填充功能 - 简化版本"""
        try:
            if not self.page:
                return "浏览器未启动，请先访问网站"
            
            result_msg = []
            
            if click_type == "input" and text:
                # 输入框操作
                input_selectors = [
                    selector if selector else "input[type='text']",
                    "input[type='search']", 
                    ".search-input", 
                    "#search", 
                    "input[name='wd']",  # 百度搜索框
                    ".nav-search-input",  # B站搜索框
                    "input[placeholder*='搜索']",
                    "input[class*='search']"
                ]
                
                input_found = False
                for sel in input_selectors:
                    try:
                        element = await self.page.wait_for_selector(sel, timeout=3000)
                        if element:
                            await element.fill(text)
                            result_msg.append(f"✅ 在输入框中输入: {text}")
                            input_found = True
                            
                            # 尝试按回车或点击搜索按钮
                            try:
                                search_buttons = [
                                    "input[type='submit']",
                                    "button[type='submit']", 
                                    ".search-btn",
                                    "#su",  # 百度搜索按钮
                                    ".nav-search-btn",  # B站搜索按钮
                                    "button[class*='search']"
                                ]
                                
                                button_clicked = False
                                for btn_sel in search_buttons:
                                    try:
                                        btn = await self.page.wait_for_selector(btn_sel, timeout=2000)
                                        if btn:
                                            await btn.click()
                                            result_msg.append(f"✅ 点击了搜索按钮")
                                            button_clicked = True
                                            break
                                    except:
                                        continue
                                
                                if not button_clicked:
                                    await self.page.keyboard.press('Enter')
                                    result_msg.append(f"✅ 按下回车键执行搜索")
                                    
                            except Exception as e:
                                result_msg.append(f"⚠️ 搜索提交失败: {e}")
                            
                            break
                    except:
                        continue
                
                if not input_found:
                    result_msg.append("❌ 未找到输入框")
                    
            elif click_type == "video" and text:
                # 点击第n个视频
                try:
                    video_index = int(text) - 1  # 转换为0基索引
                    video_selectors = [
                        ".video-item",
                        ".bili-video-card", 
                        ".video",
                        "[class*='video']",
                        "a[href*='video']"
                    ]
                    
                    video_clicked = False
                    for sel in video_selectors:
                        try:
                            videos = await self.page.query_selector_all(sel)
                            if video_index < len(videos):
                                await videos[video_index].click()
                                result_msg.append(f"✅ 点击了第{text}个视频")
                                video_clicked = True
                                break
                        except:
                            continue
                    
                    if not video_clicked:
                        result_msg.append(f"❌ 未找到第{text}个视频")
                        
                except ValueError:
                    result_msg.append("❌ 视频序号格式错误")
                    
            elif click_type == "element" and selector:
                # 通用元素点击
                try:
                    element = await self.page.wait_for_selector(selector, timeout=5000)
                    if element:
                        await element.click()
                        result_msg.append(f"✅ 点击了元素: {selector}")
                    else:
                        result_msg.append(f"❌ 未找到元素: {selector}")
                except Exception as e:
                    result_msg.append(f"❌ 点击失败: {e}")
            
            # 等待页面加载
            await asyncio.sleep(2)
            
            return "\n".join(result_msg)
            
        except Exception as e:
            logger.error(f"点击填充操作失败: {e}")
            return f"操作失败: {e}"
    
    async def execute_custom_task(self, instructions: str) -> str:
        """执行自定义浏览器任务"""
        try:
            page_info = await self.get_page_content()
            
            system_prompt = "你是一个智能浏览器助手，能够理解用户指令并提供相应的浏览器操作建议。"
            task_prompt = f"""
            用户指令: {instructions}
            
            当前页面信息:
            标题: {page_info.get('title', '')}
            URL: {page_info.get('url', '')}
            内容预览: {page_info.get('content', '')[:500]}...
            
            请根据用户指令分析当前页面，并提供：
            1. 对用户指令的理解
            2. 基于当前页面内容的分析
            3. 具体的操作建议或结果
            4. 后续行动建议
            
            请用中文回答：
            """
            
            response = self.call_ai(task_prompt, system_prompt)
            return response
            
        except Exception as e:
            logger.error(f"执行自定义任务失败: {e}")
            return f"任务执行失败: {e}"

async def demo():
    """演示功能"""
    ai_browser = Gemma3BrowserAI()
    
    try:
        print("🤖 Gemma3 4B 浏览器AI助手启动中...")
        
        # 启动浏览器
        if not await ai_browser.start_browser():
            print("❌ 浏览器启动失败")
            return
        
        print("\n📊 智能搜索演示...")
        search_result = await ai_browser.smart_search("Python机器学习入门")
        print(f"搜索分析结果:\n{search_result}\n")
        
        print("🌤️  天气查询演示...")
        weather = await ai_browser.get_weather_info("北京")
        print(f"天气信息:\n{weather}\n")
        
        print("🌐 网站访问演示...")
        website_analysis = await ai_browser.visit_website("https://www.python.org")
        print(f"网站分析:\n{website_analysis}\n")
        
        print("✅ 演示完成！")
        
    except Exception as e:
        print(f"❌ 演示过程中出错: {e}")
    
    finally:
        await ai_browser.close_browser()

async def interactive_mode():
    """交互模式"""
    ai_browser = Gemma3BrowserAI()
    
    try:
        print("=== Gemma3 4B 交互式浏览器AI ===")
        print("可用命令:")
        print("- search <关键词>: 在浏览器中搜索")
        print("- weather <城市>: 查询天气信息") 
        print("- visit <URL>: 访问网站")
        print("- analysis: 分析当前页面内容")
        print("- ask <问题>: 基于当前页面回答问题")
        print("- input <文本>: 在搜索框输入文本并搜索")
        print("- video <数字>: 点击第n个视频")
        print("- click <选择器>: 点击指定元素")
        print("- screenshot: 捕获当前页面截图")
        print("- vision <图片路径>: 视觉分析截图（可选）")
        print("- quit: 退出")
        print()
        print("🌟 简化操作示例:")
        print('input 一米八的坤    # 在搜索框输入并搜索')
        print('video 2            # 点击第2个视频')
        print('click .button      # 点击指定元素')
        print('screenshot        # 捕获页面截图')
        print('vision 图片路径    # 视觉分析')
        print()
        
        # 启动浏览器
        if not await ai_browser.start_browser():
            print("❌ 浏览器启动失败")
            return
        
        while True:
            try:
                user_input = input("🤖 请输入命令: ").strip()
                
                if user_input.lower() in ['quit', 'exit', '退出', 'q']:
                    print("👋 再见！")
                    break
                
                if user_input.startswith('search '):
                    query = user_input[7:]
                    print(f"\n🔍 正在搜索: {query}")
                    await ai_browser.simple_search(query)
                    print(f"\n✅ 已在浏览器中显示搜索结果\n")
                
                elif user_input.startswith('weather '):
                    city = user_input[8:] or "北京"
                    print(f"\n🌤️  正在查询{city}天气...")
                    result = await ai_browser.get_weather_info(city)
                    print(f"\n🌡️  天气信息:\n{result}\n")
                
                elif user_input.startswith('visit '):
                    url = user_input[6:]
                    print(f"\n🌐 正在访问: {url}")
                    await ai_browser.simple_visit(url)
                    print(f"\n✅ 已在浏览器中访问网站\n")
                
                elif user_input.strip() == 'analysis':
                    print(f"\n📊 正在分析当前页面...")
                    result = await ai_browser.analyze_current_page()
                    print(f"\n📄 页面分析结果:\n{result}\n")
                
                elif user_input.startswith('ask '):
                    question = user_input[4:]
                    print(f"\n💭 正在分析: {question}")
                    result = await ai_browser.execute_custom_task(question)
                    print(f"\n💡 AI回答:\n{result}\n")
                
                elif user_input.startswith('input '):
                    text = user_input[6:]
                    print(f"\n⌨️ 正在输入: {text}")
                    result = await ai_browser.click_and_fill(text=text, click_type="input")
                    print(f"\n{result}\n")
                
                elif user_input.startswith('video '):
                    video_num = user_input[6:]
                    print(f"\n🎥 正在点击第{video_num}个视频")
                    result = await ai_browser.click_and_fill(text=video_num, click_type="video")
                    print(f"\n{result}\n")
                
                elif user_input.startswith('click '):
                    selector = user_input[6:]
                    print(f"\n🖘️ 正在点击: {selector}")
                    result = await ai_browser.click_and_fill(selector=selector, click_type="element")
                    print(f"\n{result}\n")
                
                elif user_input == 'screenshot':
                    print(f"\n📷 正在捕获截图...")
                    result = await ai_browser.capture_screenshot()
                    print(f"\n{result}\n")
                
                elif user_input.startswith('vision '):
                    image_path = user_input[7:]
                    if not image_path:
                        print("\n请指定图片路径")
                        continue
                    print(f"\n👁️ 正在视觉分析: {image_path}")
                    prompt = "请分析这个网页截图，描述页面的主要内容、布局和重要元素。"
                    result = ai_browser.call_vision_ai(image_path, prompt)
                    print(f"\n📊 视觉分析结果:\n{result}\n")
                
                elif user_input:
                    print("❓ 未知命令，请使用 search/weather/visit/analysis/ask/auto 或 quit")
                    
            except KeyboardInterrupt:
                print("\n\n👋 程序被用户中断，再见！")
                break
            except Exception as e:
                print(f"❌ 发生错误: {str(e)}\n")
    
    finally:
        await ai_browser.close_browser()

if __name__ == "__main__":
    print("🚀 Gemma3 4B 浏览器AI助手")
    print("=" * 50)
    print("选择运行模式:")
    print("1. 演示模式 - 运行预设示例")
    print("2. 交互模式 - 自定义指令操作")
    
    choice = input("\n请选择 (1 或 2): ").strip()
    
    if choice == "1":
        print("\n🎭 启动演示模式...")
        asyncio.run(demo())
    elif choice == "2":
        print("\n💬 启动交互模式...")
        asyncio.run(interactive_mode())
    else:
        print("\n❌ 无效选择，启动演示模式...")
        asyncio.run(demo())