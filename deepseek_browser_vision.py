"""
Gemma3 4B 浏览器自动化 - 视觉增强版本
集成视觉分析功能，实现更智能的浏览器自动化
"""

import asyncio
import json
import logging
import base64
import io
from playwright.async_api import async_playwright
import ollama
from typing import Optional, List, Dict, Tuple
import time
from PIL import Image
import cv2
import numpy as np

# 设置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class Gemma3BrowserVisionAI:
    """Gemma3 4B 浏览器AI助手 - 视觉增强版"""
    
    def __init__(self):
        """初始化浏览器AI助手"""
        self.page = None
        self.browser = None
        self.context = None
        self.playwright = None
        self.model_name = "gemma3:4b"
        self.vision_model = "llava:latest"  # 视觉模型
        
        # 检查模型是否可用
        self._check_models()
        
    def _check_models(self):
        """检查Ollama模型是否可用"""
        try:
            models = ollama.list()
            model_names = [model.model for model in models.models]
            
            if self.model_name not in model_names:
                logger.warning(f"文本模型 {self.model_name} 未找到")
                logger.info("请运行: ollama pull gemma3:4b")
                
            if self.vision_model not in model_names:
                logger.warning(f"视觉模型 {self.vision_model} 未找到")
                logger.info("请运行: ollama pull llava")
                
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
    
    async def capture_screenshot(self, full_page: bool = False) -> bytes:
        """捕获页面截图"""
        try:
            if not self.page:
                raise Exception("浏览器未启动")
            
            screenshot = await self.page.screenshot(
                full_page=full_page,
                type='png'
            )
            logger.info("截图捕获成功")
            return screenshot
            
        except Exception as e:
            logger.error(f"截图失败: {e}")
            raise
    
    def call_vision_ai(self, image_data: bytes, prompt: str) -> str:
        """调用视觉AI分析图像"""
        try:
            # 将图像转换为base64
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
    
    def call_text_ai(self, prompt: str, system_prompt: str = None) -> str:
        """调用文本AI"""
        try:
            messages = []
            if system_prompt:
                messages.append({'role': 'system', 'content': system_prompt})
            messages.append({'role': 'user', 'content': prompt})
            
            response = ollama.chat(
                model=self.model_name,
                messages=messages,
                options={
                    'temperature': 0.7,
                    'num_predict': 2048
                }
            )
            return response['message']['content']
        except Exception as e:
            logger.error(f"文本AI调用失败: {e}")
            return f"AI调用失败: {e}"
    
    def has_vision_model(self) -> bool:
        """检查是否有视觉模型"""
        try:
            models = ollama.list()
            model_names = [model.model for model in models.models]
            return self.vision_model in model_names
        except Exception as e:
            logger.error(f"检查视觉模型失败: {e}")
            return False
    
    async def analyze_page_visually(self) -> str:
        """视觉分析当前页面"""
        try:
            # 首先检查视觉模型是否可用
            if not self.has_vision_model():
                return "❌ 视觉模型未安装。请运行以下命令安装：\n\n  ollama pull llava\n\n安装完成后重新运行程序。"
            
            screenshot = await self.capture_screenshot()
            
            prompt = """请详细分析这个网页截图，包括：
1. 页面类型和主要功能
2. 重要的UI元素（按钮、输入框、链接等）
3. 页面内容概要
4. 用户可能感兴趣的信息
5. 推荐的操作建议

请用中文回答，并尽可能详细。"""
            
            analysis = self.call_vision_ai(screenshot, prompt)
            return analysis
            
        except Exception as e:
            logger.error(f"视觉页面分析失败: {e}")
            return f"视觉分析失败: {e}"
    
    async def find_elements_visually(self, target_description: str) -> str:
        """视觉识别页面元素"""
        try:
            screenshot = await self.capture_screenshot()
            
            prompt = f"""请在这个网页截图中找到：{target_description}

分析要求：
1. 识别目标元素的位置
2. 描述元素的外观特征
3. 评估元素是否可点击
4. 提供操作建议
5. 如果找不到，说明原因并建议替代方案

请用中文详细回答。"""
            
            result = self.call_vision_ai(screenshot, prompt)
            return result
            
        except Exception as e:
            logger.error(f"视觉元素识别失败: {e}")
            return f"元素识别失败: {e}"
    
    async def get_operation_guidance(self, task_description: str) -> str:
        """基于视觉分析提供操作指导"""
        try:
            screenshot = await self.capture_screenshot()
            
            prompt = f"""任务目标：{task_description}

请基于这个网页截图提供详细的操作指导：
1. 分析当前页面状态
2. 确定完成任务需要的步骤
3. 识别每一步需要操作的具体元素
4. 提供操作顺序和注意事项
5. 预测可能遇到的问题及解决方案

请用中文提供具体可执行的操作步骤。"""
            
            guidance = self.call_vision_ai(screenshot, prompt)
            return guidance
            
        except Exception as e:
            logger.error(f"获取操作指导失败: {e}")
            return f"操作指导获取失败: {e}"
    
    async def smart_click_by_description(self, element_description: str) -> str:
        """通过描述智能点击元素 - 增强版"""
        try:
            # 先进行视觉分析找到元素
            screenshot = await self.capture_screenshot()
            
            prompt = f"""请在截图中找到：{element_description}
            
            如果找到了元素，请：
            1. 描述元素的确切位置（相对位置描述）
            2. 分析元素类型（按钮、链接、输入框等）
            3. 判断是否可以点击
            4. 提供可能的文本内容
            5. 分析元素的视觉特征
            
            格式：找到/未找到 - 详细描述"""
            
            vision_result = self.call_vision_ai(screenshot, prompt)
            logger.info(f"视觉分析结果: {vision_result[:200]}...")
            
            # 如果视觉分析成功找到元素，尝试通过多种策略点击
            if "找到" in vision_result:
                click_attempts = []
                
                # 策略1: 直接文本匹配（精确匹配）
                try:
                    await self.page.click(f'text="{element_description}"', timeout=3000)
                    click_attempts.append("✅ 通过精确文本匹配成功点击")
                    await asyncio.sleep(1)  # 点击后等待
                    return f"🎯 点击成功！\n📊 视觉分析：{vision_result}\n✅ {click_attempts[-1]}"
                except Exception as e:
                    click_attempts.append(f"❌ 精确文本匹配失败: {str(e)[:50]}")
                
                # 策略2: 部分文本匹配
                try:
                    await self.page.click(f'text={element_description}', timeout=3000)
                    click_attempts.append("✅ 通过部分文本匹配成功点击")
                    await asyncio.sleep(1)
                    return f"🎯 点击成功！\n📊 视觉分析：{vision_result}\n✅ {click_attempts[-1]}"
                except Exception as e:
                    click_attempts.append(f"❌ 部分文本匹配失败: {str(e)[:50]}")
                
                # 策略3: 包含文本匹配
                try:
                    await self.page.click(f'text*={element_description}', timeout=3000)
                    click_attempts.append("✅ 通过包含文本匹配成功点击")
                    await asyncio.sleep(1)
                    return f"🎯 点击成功！\n📊 视觉分析：{vision_result}\n✅ {click_attempts[-1]}"
                except Exception as e:
                    click_attempts.append(f"❌ 包含文本匹配失败: {str(e)[:50]}")
                
                # 策略4: 特定元素类型的选择器匹配
                element_selectors = self._get_element_selectors(element_description)
                
                for selector_name, selector in element_selectors.items():
                    try:
                        await self.page.click(selector, timeout=2000)
                        click_attempts.append(f"✅ 通过{selector_name}选择器成功点击")
                        await asyncio.sleep(1)
                        return f"🎯 点击成功！\n📊 视觉分析：{vision_result}\n✅ {click_attempts[-1]}"
                    except Exception as e:
                        click_attempts.append(f"❌ {selector_name}选择器失败: {str(e)[:30]}")
                
                # 策略5: 属性匹配
                attribute_selectors = [
                    f'[title*="{element_description}"]',
                    f'[aria-label*="{element_description}"]',
                    f'[placeholder*="{element_description}"]',
                    f'[alt*="{element_description}"]',
                    f'[value*="{element_description}"]'
                ]
                
                for selector in attribute_selectors:
                    try:
                        await self.page.click(selector, timeout=2000)
                        click_attempts.append(f"✅ 通过属性选择器 {selector[:30]}... 成功点击")
                        await asyncio.sleep(1)
                        return f"🎯 点击成功！\n📊 视觉分析：{vision_result}\n✅ {click_attempts[-1]}"
                    except Exception as e:
                        click_attempts.append(f"❌ 属性选择器失败: {str(e)[:30]}")
                
                # 策略6: CSS选择器组合
                combined_selectors = [
                    f'button:has-text("{element_description}")',
                    f'a:has-text("{element_description}")',
                    f'input[type="submit"]:has-text("{element_description}")',
                    f'div:has-text("{element_description}")',
                    f'span:has-text("{element_description}")',
                    f'li:has-text("{element_description}")'
                ]
                
                for selector in combined_selectors:
                    try:
                        await self.page.click(selector, timeout=2000)
                        click_attempts.append(f"✅ 通过组合选择器成功点击")
                        await asyncio.sleep(1)
                        return f"🎯 点击成功！\n📊 视觉分析：{vision_result}\n✅ {click_attempts[-1]}"
                    except Exception as e:
                        click_attempts.append(f"❌ 组合选择器失败: {str(e)[:30]}")
                
                # 所有策略都失败
                return f"🔍 找到元素但点击失败\n📊 视觉分析：{vision_result}\n\n🔧 尝试记录：\n" + "\n".join(click_attempts[:10])  # 只显示前10个尝试
            else:
                # 未找到元素，提供建议
                suggestions = await self._get_click_suggestions()
                return f"❌ 未找到指定元素：{element_description}\n📊 视觉分析：{vision_result}\n\n💡 建议尝试：\n{suggestions}"
                
        except Exception as e:
            logger.error(f"智能点击失败: {e}")
            return f"❌ 智能点击失败: {e}"
    
    def _get_element_selectors(self, description: str) -> Dict[str, str]:
        """根据描述生成特定元素类型的选择器"""
        selectors = {}
        desc_lower = description.lower()
        
        # 搜索框相关
        if any(keyword in desc_lower for keyword in ['搜索', 'search', '输入', 'input']):
            selectors.update({
                '搜索框通用': 'input[type="text"], input[type="search"]',
                '百度搜索框': 'input[name="wd"], #kw',
                'B站搜索框': '.nav-search-input, .search-input',
                '知乎搜索框': '.SearchBox-input, input[placeholder*="搜索"]',
                '搜索按钮': 'input[type="submit"], .search-btn, #su'
            })
        
        # 按钮相关
        if any(keyword in desc_lower for keyword in ['按钮', 'button', '点击']):
            selectors.update({
                '按钮通用': 'button, input[type="button"], input[type="submit"]',
                '百度一下': '#su, .btn-search',
                '登录按钮': 'button:has-text("登录"), a:has-text("登录")',
                '提交按钮': 'button[type="submit"], input[type="submit"]'
            })
        
        # 链接相关
        if any(keyword in desc_lower for keyword in ['链接', 'link', '更多']):
            selectors.update({
                '链接通用': 'a[href]',
                '导航链接': 'nav a, .nav a, .navigation a'
            })
        
        # 特定网站元素
        if '百度' in desc_lower:
            selectors.update({
                '百度特定': '#kw, #su, .s_ipt, .s_btn'
            })
        elif 'b站' in desc_lower or '哔哩' in desc_lower:
            selectors.update({
                'B站特定': '.nav-search-input, .nav-search-btn, .primary-btn'
            })
        
        return selectors
    
    async def _get_click_suggestions(self) -> str:
        """获取点击建议"""
        try:
            # 获取当前页面的可点击元素
            clickable_elements = await self.page.evaluate("""
                () => {
                    const elements = [];
                    
                    // 查找所有可点击元素
                    const selectors = [
                        'button', 'a[href]', 'input[type="submit"]', 
                        'input[type="button"]', '[onclick]', '[role="button"]'
                    ];
                    
                    selectors.forEach(selector => {
                        document.querySelectorAll(selector).forEach(el => {
                            const text = el.innerText || el.value || el.title || el.alt || el.placeholder;
                            if (text && text.length < 50) {
                                elements.push(text.trim());
                            }
                        });
                    });
                    
                    return [...new Set(elements)].slice(0, 10); // 去重并限制10个
                }
            """)
            
            if clickable_elements:
                suggestions = "\n".join([f"- vclick {elem}" for elem in clickable_elements[:5]])
                return f"当前页面可点击的元素：\n{suggestions}"
            else:
                return "建议先使用 'vision' 命令分析页面，或使用 'find <描述>' 查找具体元素"
        except Exception as e:
            return "无法获取页面元素建议，请尝试使用 'vision' 命令分析页面"
    
    async def enhanced_find_and_click(self, target_type: str, identifier: str = None) -> str:
        """增强版查找并点击 - 支持特定类型的元素"""
        try:
            result_msg = []
            
            if target_type == "search_box":
                # 搜索框特化处理
                search_selectors = [
                    'input[name="wd"]',  # 百度
                    '#kw',  # 百度备用
                    '.nav-search-input',  # B站
                    '.search-input',  # 通用
                    'input[type="search"]',  # 通用搜索
                    'input[type="text"]',  # 通用文本
                    'input[placeholder*="搜索"]',  # 包含搜索的占位符
                    '.SearchBox-input'  # 知乎
                ]
                
                for selector in search_selectors:
                    try:
                        element = await self.page.wait_for_selector(selector, timeout=2000)
                        if element:
                            await element.click()
                            result_msg.append(f"✅ 成功点击搜索框: {selector}")
                            return "\n".join(result_msg)
                    except:
                        continue
                
                result_msg.append("❌ 未找到搜索框")
                
            elif target_type == "search_result" and identifier:
                # 搜索结果特化处理
                try:
                    # 尝试按序号点击（如 "第一个"、"第二个"）
                    if "第" in identifier and ("个" in identifier or "条" in identifier):
                        import re
                        match = re.search(r'第([一二三四五六七八九十])', identifier)
                        if match:
                            chinese_num = match.group(1)
                            num_map = {'一': 1, '二': 2, '三': 3, '四': 4, '五': 5, '六': 6, '七': 7, '八': 8, '九': 9, '十': 10}
                            index = num_map.get(chinese_num, 1) - 1
                            
                            # 尝试不同的搜索结果选择器
                            result_selectors = [
                                '.result h3 a',  # 百度搜索结果
                                '.video-item',  # B站视频
                                '.List-item',  # 知乎
                                '.result-item a'  # 通用
                            ]
                            
                            for selector in result_selectors:
                                try:
                                    elements = await self.page.query_selector_all(selector)
                                    if index < len(elements):
                                        await elements[index].click()
                                        result_msg.append(f"✅ 成功点击{identifier}: {selector}")
                                        return "\n".join(result_msg)
                                except:
                                    continue
                    
                    # 尝试直接文本匹配
                    await self.page.click(f'text*={identifier}', timeout=3000)
                    result_msg.append(f"✅ 成功点击搜索结果: {identifier}")
                    
                except Exception as e:
                    result_msg.append(f"❌ 点击搜索结果失败: {e}")
            
            return "\n".join(result_msg) if result_msg else "❌ 未找到目标元素"
            
        except Exception as e:
            logger.error(f"增强查找点击失败: {e}")
            return f"增强点击失败: {e}"
    
    async def fill_input_by_description(self, element_description: str, text_content: str) -> str:
        """通过描述智能填入文本"""
        try:
            # 先进行视觉分析找到输入框
            screenshot = await self.capture_screenshot()
            
            prompt = f"""请在截图中找到：{element_description}
            
            如果找到了输入框，请：
            1. 描述输入框的确切位置
            2. 分析输入框类型（文本框、搜索框等）
            3. 提供占位符文本（如果有）
            4. 判断是否可以输入文本
            
            格式：找到/未找到 - 详细描述"""
            
            vision_result = self.call_vision_ai(screenshot, prompt)
            logger.info(f"视觉分析结果: {vision_result[:200]}...")
            
            # 如果视觉分析成功找到输入框，尝试多种策略填入文本
            if "找到" in vision_result:
                input_attempts = []
                
                # 策略1: 特定输入框选择器
                input_selectors = self._get_input_selectors(element_description)
                
                for selector_name, selector in input_selectors.items():
                    try:
                        element = await self.page.wait_for_selector(selector, timeout=2000)
                        if element:
                            await element.fill(text_content)
                            input_attempts.append(f"✅ 通过{selector_name}选择器成功输入")
                            await asyncio.sleep(0.5)
                            return f"📝 文本输入成功！\n📊 视觉分析：{vision_result}\n✅ {input_attempts[-1]}\n💬 输入内容：{text_content}"
                    except Exception as e:
                        input_attempts.append(f"❌ {selector_name}选择器失败: {str(e)[:30]}")
                
                # 策略2: 属性匹配
                attribute_selectors = [
                    f'input[placeholder*="{element_description}"]',
                    f'input[title*="{element_description}"]',
                    f'input[aria-label*="{element_description}"]',
                    f'textarea[placeholder*="{element_description}"]'
                ]
                
                for selector in attribute_selectors:
                    try:
                        element = await self.page.wait_for_selector(selector, timeout=2000)
                        if element:
                            await element.fill(text_content)
                            input_attempts.append(f"✅ 通过属性选择器成功输入")
                            await asyncio.sleep(0.5)
                            return f"📝 文本输入成功！\n📊 视觉分析：{vision_result}\n✅ {input_attempts[-1]}\n💬 输入内容：{text_content}"
                    except Exception as e:
                        input_attempts.append(f"❌ 属性选择器失败: {str(e)[:30]}")
                
                # 策略3: 通用输入框选择器
                generic_selectors = [
                    'input[type="text"]',
                    'input[type="search"]',
                    'input:not([type="button"]):not([type="submit"]):not([type="radio"]):not([type="checkbox"])',
                    'textarea'
                ]
                
                for selector in generic_selectors:
                    try:
                        elements = await self.page.query_selector_all(selector)
                        # 尝试找到最可能的输入框
                        for element in elements:
                            # 检查是否可见且可编辑
                            is_visible = await element.is_visible()
                            if is_visible:
                                await element.fill(text_content)
                                input_attempts.append(f"✅ 通过通用选择器 {selector} 成功输入")
                                await asyncio.sleep(0.5)
                                return f"📝 文本输入成功！\n📊 视觉分析：{vision_result}\n✅ {input_attempts[-1]}\n💬 输入内容：{text_content}"
                    except Exception as e:
                        input_attempts.append(f"❌ 通用选择器 {selector} 失败: {str(e)[:30]}")
                
                # 所有策略都失败
                return f"🔍 找到输入框但输入失败\n📊 视觉分析：{vision_result}\n\n🔧 尝试记录：\n" + "\n".join(input_attempts[:8])
            else:
                # 未找到输入框，提供建议
                input_suggestions = await self._get_input_suggestions()
                return f"❌ 未找到指定输入框：{element_description}\n📊 视觉分析：{vision_result}\n\n💡 建议尝试：\n{input_suggestions}"
                
        except Exception as e:
            logger.error(f"智能文本输入失败: {e}")
            return f"❌ 文本输入失败: {e}"
    
    def _get_input_selectors(self, description: str) -> Dict[str, str]:
        """根据描述生成输入框选择器"""
        selectors = {}
        desc_lower = description.lower()
        
        # 搜索框相关
        if any(keyword in desc_lower for keyword in ['搜索', 'search']):
            selectors.update({
                '百度搜索框': 'input[name="wd"], #kw',
                'B站搜索框': '.nav-search-input, .search-input',
                '知乎搜索框': '.SearchBox-input',
                '搜索框通用': 'input[type="search"], input[placeholder*="搜索"]'
            })
        
        # 输入框相关
        if any(keyword in desc_lower for keyword in ['输入', 'input', '文本']):
            selectors.update({
                '文本输入框': 'input[type="text"]',
                '通用输入框': 'input:not([type="button"]):not([type="submit"])',
                '文本区域': 'textarea'
            })
        
        # 登录相关
        if any(keyword in desc_lower for keyword in ['用户', '登录', 'user']):
            selectors.update({
                '用户名输入框': 'input[name="username"], input[name="user"], input[type="email"]'
            })
        
        if any(keyword in desc_lower for keyword in ['密码', 'password']):
            selectors.update({
                '密码输入框': 'input[type="password"]'
            })
        
        # 邮箱相关
        if any(keyword in desc_lower for keyword in ['邮箱', 'email']):
            selectors.update({
                '邮箱输入框': 'input[type="email"], input[name="email"]'
            })
        
        return selectors
    
    async def _get_input_suggestions(self) -> str:
        """获取输入框建议"""
        try:
            # 获取当前页面的输入框
            input_elements = await self.page.evaluate("""
                () => {
                    const elements = [];
                    
                    // 查找所有输入框
                    const selectors = [
                        'input[type="text"]', 'input[type="search"]', 'input[type="email"]',
                        'input[type="password"]', 'textarea', 'input:not([type="button"]):not([type="submit"])'
                    ];
                    
                    selectors.forEach(selector => {
                        document.querySelectorAll(selector).forEach(el => {
                            const placeholder = el.placeholder || el.title || el.name || el.id;
                            if (placeholder && el.offsetParent !== null) { // 只获取可见元素
                                elements.push(placeholder);
                            }
                        });
                    });
                    
                    return [...new Set(elements)].slice(0, 8); // 去重并限制8个
                }
            """)
            
            if input_elements:
                suggestions = "\n".join([f"- vinput {elem} 您的文本" for elem in input_elements[:5]])
                return f"当前页面可输入的元素：\n{suggestions}"
            else:
                return "建议先使用 'vision' 命令分析页面，查找输入框"
        except Exception as e:
            return "无法获取页面输入框建议，请尝试使用 'vision' 命令分析页面"
    
    async def smart_fill_and_submit(self, search_text: str) -> str:
        """智能搜索流程：填入文本并提交"""
        try:
            result_msgs = []
            
            # 步靄1: 找到并点击搜索框
            click_result = await self.enhanced_find_and_click("search_box")
            result_msgs.append(f"步靄1 - 点击搜索框: {click_result}")
            
            if "成功" in click_result:
                await asyncio.sleep(1)
                
                # 步靄2: 填入文本
                fill_result = await self.fill_input_by_description("搜索框", search_text)
                result_msgs.append(f"步靄2 - 填入文本: {fill_result}")
                
                if "成功" in fill_result:
                    await asyncio.sleep(1)
                    
                    # 步靄3: 提交搜索（按回车或点击搜索按钮）
                    try:
                        # 尝试按回车
                        await self.page.keyboard.press('Enter')
                        result_msgs.append("步靄3 - 提交搜索: ✅ 按回车成功")
                        await asyncio.sleep(2)
                    except:
                        # 如果回车失败，尝试点击搜索按钮
                        search_btn_result = await self.smart_click_by_description("搜索按钮")
                        result_msgs.append(f"步靄3 - 点击搜索按钮: {search_btn_result}")
                    
                    return f"🎉 智能搜索完成！\n\n" + "\n\n".join(result_msgs)
                else:
                    return f"❌ 文本填入失败\n\n" + "\n\n".join(result_msgs)
            else:
                return f"❌ 搜索框点击失败\n\n" + "\n\n".join(result_msgs)
                
        except Exception as e:
            logger.error(f"智能搜索失败: {e}")
            return f"❌ 智能搜索失败: {e}"
    
    async def visual_search_and_analysis(self, query: str) -> str:
        """视觉搜索并分析结果"""
        try:
            # 执行搜索
            await self.simple_visit(f"https://www.baidu.com/s?wd={query}")
            await asyncio.sleep(3)
            
            # 获取截图并分析
            screenshot = await self.capture_screenshot()
            
            prompt = f"""这是关于"{query}"的搜索结果页面截图。

请提供详细分析：
1. 搜索结果的类型和数量
2. 最相关的搜索结果（刁3-5个）
3. 是否有特殊内容（图片、视频、新闻等）
4. 页面布局和用户体验评价
5. 推荐用户下一步操作

请用中文详细回答。"""
            
            visual_analysis = self.call_vision_ai(screenshot, prompt)
            
            # 结合文本分析
            page_info = await self.get_page_content()
            text_analysis = self.call_text_ai(
                f"基于搜索结果页面分析：{page_info.get('content', '')[:1000]}",
                "你是专业的搜索结果分析师，请提供简洁的信息摘要。"
            )
            
            return f"🔍 搜索查询：{query}\n\n📊 视觉分析：\n{visual_analysis}\n\n📝 文本分析：\n{text_analysis}"
            
        except Exception as e:
            logger.error(f"视觉搜索分析失败: {e}")
            return f"搜索分析失败: {e}"
        """视觉搜索并分析结果"""
        try:
            # 执行搜索
            await self.simple_visit(f"https://www.baidu.com/s?wd={query}")
            await asyncio.sleep(3)
            
            # 获取截图并分析
            screenshot = await self.capture_screenshot()
            
            prompt = f"""这是关于"{query}"的搜索结果页面截图。

请提供详细分析：
1. 搜索结果的类型和数量
2. 最相关的搜索结果（前3-5个）
3. 是否有特殊内容（图片、视频、新闻等）
4. 页面布局和用户体验评价
5. 推荐用户下一步操作

请用中文详细回答。"""
            
            visual_analysis = self.call_vision_ai(screenshot, prompt)
            
            # 结合文本分析
            page_info = await self.get_page_content()
            text_analysis = self.call_text_ai(
                f"基于搜索结果页面分析：{page_info.get('content', '')[:1000]}",
                "你是专业的搜索结果分析师，请提供简洁的信息摘要。"
            )
            
            return f"🔍 搜索查询：{query}\n\n📊 视觉分析：\n{visual_analysis}\n\n📝 文本分析：\n{text_analysis}"
            
        except Exception as e:
            logger.error(f"视觉搜索分析失败: {e}")
            return f"搜索分析失败: {e}"
    
    async def simple_visit(self, url: str) -> None:
        """访问网站"""
        try:
            if not self.page:
                raise Exception("浏览器未启动，请先启动浏览器")
            
            logger.info(f"正在访问: {url}")
            await self.page.goto(url)
            await self.page.wait_for_load_state('networkidle')
            
        except Exception as e:
            logger.error(f"访问网站失败: {e}")
            raise
    
    async def get_page_content(self) -> Dict[str, str]:
        """获取页面文本内容"""
        try:
            if not self.page:
                return {"error": "浏览器未启动"}
                
            title = await self.page.title()
            url = self.page.url
            
            content = await self.page.evaluate("""
                () => {
                    const scripts = document.querySelectorAll('script, style');
                    scripts.forEach(s => s.remove());
                    
                    const main = document.querySelector('main, .main, #main, .content, #content') || document.body;
                    const text = main.innerText || main.textContent || '';
                    
                    return text.substring(0, 2000);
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

async def demo_vision():
    """演示视觉功能"""
    ai_browser = Gemma3BrowserVisionAI()
    
    try:
        print("🤖 Gemma3 4B 视觉浏览器AI助手启动中...")
        
        # 询问用户想使用哪种浏览器
        print("\n请选择浏览器类型:")
        print("1. 系统Chrome浏览器（推荐）")
        print("2. Playwright内置Chromium")
        
        browser_choice = input("请选择 (1 或 2, 默认为1): ").strip() or "1"
        use_system_browser = browser_choice == "1"
        
        if not await ai_browser.start_browser(headless=False, use_system_browser=use_system_browser):
            print("❌ 浏览器启动失败")
            return
        
        print("\n🔍 视觉搜索演示...")
        await ai_browser.simple_visit("https://www.baidu.com")
        await asyncio.sleep(2)
        
        print("📊 正在进行视觉页面分析...")
        visual_analysis = await ai_browser.analyze_page_visually()
        print(f"视觉分析结果:\n{visual_analysis}\n")
        
        print("🎯 元素识别演示...")
        element_analysis = await ai_browser.find_elements_visually("搜索框")
        print(f"元素识别结果:\n{element_analysis}\n")
        
        print("✅ 视觉功能演示完成！")
        
    except Exception as e:
        print(f"❌ 演示过程中出错: {e}")
    
    finally:
        await ai_browser.close_browser()

async def interactive_vision_mode():
    """视觉交互模式"""
    ai_browser = Gemma3BrowserVisionAI()
    browser_started = False
    
    try:
        print("=== Gemma3 4B 视觉交互式浏览器AI ===")
        print("视觉功能命令:")
        print("- vision: 分析当前页面截图")
        print("- find <描述>: 视觉识别页面元素")
        print("- guide <任务>: 获取任务操作指导")
        print("- vclick <描述>: 智能点击元素")
        print("- vinput <描述> <文本>: 智能文本输入")
        print("- vsearch <关键词>: 视觉搜索分析")
        print("- smartsearch <关键词>: 智能搜索（填入+提交）")
        print("- visit <URL>: 访问网站")
        print("- screenshot: 保存当前页面截图")
        print("- clicksearch: 智能点击搜索框")
        print("- clickresult <序号|描述>: 点击搜索结果")
        print("- suggest: 获取当前页面可点击元素建议")
        print("- inputhelp: 获取当前页面输入框建议")
        print("- quit: 退出")
        print()
        print("💡 vclick使用示例:")
        print("  vclick 搜索框    # 点击搜索输入框")
        print("  vclick 百度一下  # 点击搜索按钮")
        print("  vclick 第一个结果 # 点击第一个搜索结果")
        print()
        print("📝 vinput使用示例:")
        print("  vinput 搜索框 Python教程    # 在搜索框输入'Python教程'")
        print("  vinput 用户名 user123      # 在用户名输入框输入'user123'")
        print("  vinput 邮箱 test@email.com  # 在邮箱输入框输入邮箱")
        print()
        print("🚀 smartsearch使用示例:")
        print("  smartsearch Python教程  # 一键搜索：点击搜索框+输入+提交")
        print()
        print("💡 提示: 首次访问网站时会自动询问浏览器类型")
        print()
        
        while True:
            try:
                user_input = input("🤖 请输入命令: ").strip()
                
                if user_input.lower() in ['quit', 'exit', '退出', 'q']:
                    print("👋 再见！")
                    break
                
                # 检查是否需要启动浏览器
                if not browser_started and (user_input.startswith('visit ') or user_input in ['vision', 'screenshot', 'clicksearch', 'suggest', 'inputhelp'] or 
                                           user_input.startswith('find ') or user_input.startswith('guide ') or 
                                           user_input.startswith('vclick ') or user_input.startswith('vsearch ') or
                                           user_input.startswith('vinput ') or user_input.startswith('smartsearch ') or
                                           user_input.startswith('clickresult ')):
                    print("\n🎯 首次使用，请选择浏览器类型:")
                    print("1. 系统Chrome浏览器（推荐）")
                    print("2. Playwright内置Chromium")
                    
                    browser_choice = input("请选择 (1 或 2, 默认为1): ").strip() or "1"
                    use_system_browser = browser_choice == "1"
                    
                    print(f"\n🚀 正在启动{'Chrome浏览器' if use_system_browser else 'Playwright浏览器'}...")
                    if not await ai_browser.start_browser(headless=False, use_system_browser=use_system_browser):
                        print("❌ 浏览器启动失败")
                        continue
                    browser_started = True
                    print("✅ 浏览器启动成功！")
                
                if user_input == 'vision':
                    if not browser_started:
                        print("❌ 请先访问一个网站")
                        continue
                    print("\n📊 正在进行视觉分析...")
                    result = await ai_browser.analyze_page_visually()
                    print(f"\n🖼️ 视觉分析结果:\n{result}\n")
                
                elif user_input.startswith('find '):
                    if not browser_started:
                        print("❌ 请先访问一个网站")
                        continue
                    description = user_input[5:]
                    print(f"\n🔍 正在查找: {description}")
                    result = await ai_browser.find_elements_visually(description)
                    print(f"\n🎯 元素识别结果:\n{result}\n")
                
                elif user_input.startswith('guide '):
                    if not browser_started:
                        print("❌ 请先访问一个网站")
                        continue
                    task = user_input[6:]
                    print(f"\n🗺️ 正在获取操作指导: {task}")
                    result = await ai_browser.get_operation_guidance(task)
                    print(f"\n📋 操作指导:\n{result}\n")
                
                elif user_input.startswith('vclick '):
                    if not browser_started:
                        print("❌ 请先访问一个网站")
                        continue
                    element = user_input[7:]
                    print(f"\n🖱️ 正在智能点击: {element}")
                    result = await ai_browser.smart_click_by_description(element)
                    print(f"\n{result}\n")
                
                elif user_input.startswith('vsearch '):
                    query = user_input[8:]
                    print(f"\n🔍 正在视觉搜索: {query}")
                    result = await ai_browser.visual_search_and_analysis(query)
                    print(f"\n{result}\n")
                
                elif user_input.startswith('visit '):
                    url = user_input[6:]
                    print(f"\n🌐 正在访问: {url}")
                    try:
                        await ai_browser.simple_visit(url)
                        print("✅ 访问完成\n")
                    except Exception as e:
                        print(f"❌ 访问失败: {e}\n")
                
                elif user_input == 'clicksearch':
                    if not browser_started:
                        print("❌ 请先访问一个网站")
                        continue
                    print("\n🎯 正在智能点击搜索框...")
                    result = await ai_browser.enhanced_find_and_click("search_box")
                    print(f"\n{result}\n")
                
                elif user_input.startswith('clickresult '):
                    if not browser_started:
                        print("❌ 请先访问一个网站")
                        continue
                    identifier = user_input[12:]
                    print(f"\n🎯 正在点击搜索结果: {identifier}")
                    result = await ai_browser.enhanced_find_and_click("search_result", identifier)
                    print(f"\n{result}\n")
                
                elif user_input == 'suggest':
                    if not browser_started:
                        print("❌ 请先访问一个网站")
                        continue
                    print("\n💡 获取页面元素建议...")
                    suggestions = await ai_browser._get_click_suggestions()
                    print(f"\n{suggestions}\n")
                
                elif user_input == 'screenshot':
                    if not browser_started:
                        print("❌ 请先访问一个网站")
                        continue
                    print("\n📷 正在保存截图...")
                    screenshot = await ai_browser.capture_screenshot()
                    with open('page_screenshot.png', 'wb') as f:
                        f.write(screenshot)
                    print("✅ 截图已保存为 page_screenshot.png\n")
                
                elif user_input == 'clicksearch':
                    if not browser_started:
                        print("❌ 请先访问一个网站")
                        continue
                    print("\n🎯 正在智能点击搜索框...")
                    result = await ai_browser.enhanced_find_and_click("search_box")
                    print(f"\n{result}\n")
                
                elif user_input.startswith('clickresult '):
                    if not browser_started:
                        print("❌ 请先访问一个网站")
                        continue
                    identifier = user_input[12:]
                    print(f"\n🎯 正在点击搜索结果: {identifier}")
                    result = await ai_browser.enhanced_find_and_click("search_result", identifier)
                    print(f"\n{result}\n")
                
                elif user_input == 'suggest':
                    if not browser_started:
                        print("❌ 请先访问一个网站")
                        continue
                    print("\n💡 获取页面元素建议...")
                    suggestions = await ai_browser._get_click_suggestions()
                    print(f"\n{suggestions}\n")
                
                elif user_input.startswith('vinput '):
                    if not browser_started:
                        print("❌ 请先访问一个网站")
                        continue
                    
                    # 解析vinput命令：vinput <描述> <文本>
                    parts = user_input[7:].split(' ', 1)  # 去掉'vinput '后分割一次
                    if len(parts) < 2:
                        print("❌ 命令格式错误，请使用： vinput <元素描述> <输入文本>")
                        print("示例： vinput 搜索框 Python教程")
                        continue
                    
                    element_desc, text_content = parts[0], parts[1]
                    print(f"\n📝 正在智能输入: '{text_content}' 到 '{element_desc}'")
                    result = await ai_browser.fill_input_by_description(element_desc, text_content)
                    print(f"\n{result}\n")
                
                elif user_input.startswith('smartsearch '):
                    if not browser_started:
                        print("❌ 请先访问一个网站")
                        continue
                    search_text = user_input[12:]
                    print(f"\n🚀 正在执行智能搜索: {search_text}")
                    result = await ai_browser.smart_fill_and_submit(search_text)
                    print(f"\n{result}\n")
                
                elif user_input == 'inputhelp':
                    if not browser_started:
                        print("❌ 请先访问一个网站")
                        continue
                    print("\n💡 获取输入框建议...")
                    suggestions = await ai_browser._get_input_suggestions()
                    print(f"\n{suggestions}\n")
                    
            except KeyboardInterrupt:
                print("\n\n👋 程序被用户中断，再见！")
                break
            except Exception as e:
                print(f"❌ 发生错误: {str(e)}\n")
    
    finally:
        if browser_started:
            await ai_browser.close_browser()

if __name__ == "__main__":
    print("🚀 Gemma3 4B 视觉浏览器AI助手")
    print("=" * 50)
    print("选择运行模式:")
    print("1. 视觉功能演示")
    print("2. 视觉交互模式") 
    
    choice = input("\n请选择 (1 或 2): ").strip()
    
    if choice == "1":
        print("\n🎭 启动视觉演示模式...")
        asyncio.run(demo_vision())
    elif choice == "2":
        print("\n💬 启动视觉交互模式...")
        asyncio.run(interactive_vision_mode())
    else:
        print("\n❌ 无效选择，启动视觉演示模式...")
        asyncio.run(demo_vision())