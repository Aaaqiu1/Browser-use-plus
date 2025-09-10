"""
直接实现版本 - 不依赖browser-use库
使用Playwright + Ollama直接实现浏览器自动化
"""

import asyncio
import json
import logging
from playwright.async_api import async_playwright
import ollama
from typing import Optional

# 设置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class DirectBrowserBot:
    """直接实现的浏览器自动化机器人"""
    
    def __init__(self):
        """初始化机器人"""
        self.page = None
        self.browser = None
        self.context = None
        self.model_name = "deepseek-r1:8b"
        
    async def start_browser(self):
        """启动浏览器"""
        try:
            self.playwright = await async_playwright().start()
            
            # 启动浏览器（使用Chromium）
            self.browser = await self.playwright.chromium.launch(
                headless=False,  # 显示浏览器窗口
                args=['--no-sandbox', '--disable-dev-shm-usage']
            )
            
            # 创建浏览器上下文
            self.context = await self.browser.new_context(
                viewport={'width': 1920, 'height': 1080},
                user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
            )
            
            # 创建新页面
            self.page = await self.context.new_page()
            
            logger.info("浏览器启动成功")
            return True
            
        except Exception as e:
            logger.error(f"启动浏览器失败: {e}")
            return False
    
    async def close_browser(self):
        """关闭浏览器"""
        try:
            if self.page:
                await self.page.close()
            if self.context:
                await self.context.close()
            if self.browser:
                await self.browser.close()
            if hasattr(self, 'playwright'):
                await self.playwright.stop()
            logger.info("浏览器已关闭")
        except Exception as e:
            logger.error(f"关闭浏览器时出错: {e}")
    
    def call_llm(self, prompt: str) -> str:
        """调用Deep Seek R1 8B模型"""
        try:
            response = ollama.chat(
                model=self.model_name,
                messages=[{
                    'role': 'user',
                    'content': prompt
                }],
                options={
                    'temperature': 0.7,
                    'num_predict': 1024
                }
            )
            return response['message']['content']
        except Exception as e:
            logger.error(f"调用模型失败: {e}")
            return f"模型调用失败: {e}"
    
    async def get_page_info(self) -> str:
        """获取当前页面信息"""
        try:
            if not self.page:
                return "浏览器未启动"
                
            title = await self.page.title()
            url = self.page.url
            
            # 获取页面主要文本内容（前1000字符）
            content = await self.page.evaluate("""
                () => {
                    const text = document.body.innerText || document.body.textContent || '';
                    return text.substring(0, 1000);
                }
            """)
            
            return f"页面标题: {title}\n当前URL: {url}\n页面内容预览: {content}"
            
        except Exception as e:
            logger.error(f"获取页面信息失败: {e}")
            return f"获取页面信息失败: {e}"
    
    async def search_baidu(self, query: str):
        """在百度搜索"""
        try:
            if not self.page:
                await self.start_browser()
            
            # 访问百度
            await self.page.goto('https://www.baidu.com')
            await self.page.wait_for_load_state('networkidle')
            
            # 等待页面加载完成
            await asyncio.sleep(2)
            
            # 尝试多个可能的搜索框选择器
            search_selectors = ['#kw', 'input[name="wd"]', '.s_ipt', 'input[type="text"]']
            search_box = None
            
            for selector in search_selectors:
                try:
                    search_box = await self.page.wait_for_selector(selector, timeout=5000)
                    if search_box:
                        break
                except:
                    continue
            
            if not search_box:
                logger.error("未找到搜索框")
                return []
            
            # 输入搜索词
            await search_box.fill(query)
            
            # 点击搜索按钮或按回车
            try:
                search_btn = await self.page.wait_for_selector('#su', timeout=2000)
                await search_btn.click()
            except:
                await self.page.keyboard.press('Enter')
            
            await self.page.wait_for_load_state('networkidle')
            await asyncio.sleep(3)
            
            # 获取搜索结果
            results = await self.page.evaluate("""
                () => {
                    const results = [];
                    // 尝试多个可能的结果选择器
                    const selectors = ['.result', '.c-container', '[data-log]', '.result-op'];
                    let items = [];
                    
                    for (const selector of selectors) {
                        items = document.querySelectorAll(selector);
                        if (items.length > 0) break;
                    }
                    
                    for (let i = 0; i < Math.min(5, items.length); i++) {
                        const item = items[i];
                        
                        // 尝试多个标题选择器
                        const titleSelectors = ['h3 a', '.t', 'h3', 'a[href]'];
                        let title = null;
                        
                        for (const titleSel of titleSelectors) {
                            title = item.querySelector(titleSel);
                            if (title && title.textContent.trim()) break;
                        }
                        
                        // 尝试多个描述选择器
                        const descSelectors = ['.c-abstract', '.c-span18', '.c-span-last', 'span'];
                        let desc = null;
                        
                        for (const descSel of descSelectors) {
                            desc = item.querySelector(descSel);
                            if (desc && desc.textContent.trim()) break;
                        }
                        
                        if (title && title.textContent.trim()) {
                            results.push({
                                title: title.textContent.trim(),
                                description: desc ? desc.textContent.trim() : '无描述'
                            });
                        }
                    }
                    return results;
                }
            """)
            
            logger.info(f"搜索 '{query}' 完成，找到 {len(results)} 个结果")
            return results
            
        except Exception as e:
            logger.error(f"百度搜索失败: {e}")
            return []
    
    async def get_weather(self, city: str = "北京"):
        """获取天气信息"""
        try:
            query = f"{city}天气"
            await self.search_baidu(query)
            
            # 获取天气信息
            page_info = await self.get_page_info()
            
            # 使用AI分析页面内容提取天气信息
            prompt = f"""
            请从以下网页内容中提取{city}的天气信息，包括：
            1. 当前温度
            2. 天气状况（晴、雨、云等）
            3. 今明两天的天气预报
            
            网页内容：
            {page_info}
            
            请用简洁的中文回答：
            """
            
            weather_info = self.call_llm(prompt)
            return weather_info
            
        except Exception as e:
            logger.error(f"获取天气失败: {e}")
            return f"获取天气失败: {e}"
    
    async def smart_search(self, query: str):
        """智能搜索并分析结果"""
        try:
            # 执行搜索
            results = await self.search_baidu(query)
            
            if not results:
                return "搜索无结果"
            
            # 使用AI分析搜索结果
            results_text = ""
            for i, result in enumerate(results, 1):
                results_text += f"{i}. {result['title']}\n   {result['description']}\n\n"
            
            prompt = f"""
            请分析以下关于'{query}'的搜索结果，并提供一个简洁的总结：
            
            搜索结果：
            {results_text}
            
            请用中文回答，包括：
            1. 主要信息摘要
            2. 重要发现
            3. 相关建议（如果适用）
            """
            
            analysis = self.call_llm(prompt)
            return analysis
            
        except Exception as e:
            logger.error(f"智能搜索失败: {e}")
            return f"智能搜索失败: {e}"
    
    async def navigate_to_url(self, url: str):
        """导航到指定URL"""
        try:
            if not self.page:
                await self.start_browser()
            
            await self.page.goto(url)
            await self.page.wait_for_load_state('networkidle')
            
            page_info = await self.get_page_info()
            logger.info(f"成功访问: {url}")
            return page_info
            
        except Exception as e:
            logger.error(f"访问网页失败: {e}")
            return f"访问网页失败: {e}"

async def demo():
    """演示功能"""
    bot = DirectBrowserBot()
    
    try:
        print("🤖 Deep Seek R1 直接实现浏览器助手启动中...")
        
        # 启动浏览器
        if not await bot.start_browser():
            print("❌ 浏览器启动失败")
            return
        
        print("\n📊 百度搜索演示...")
        await bot.search_baidu("Python人工智能")
        print("✅ 已在浏览器中显示搜索结果\n")
        
        print("🌤️  天气查询演示...")
        weather = await bot.get_weather("上海")
        print(f"天气信息:\n{weather}\n")
        
        print("✅ 演示完成！")
        
    except Exception as e:
        print(f"❌ 演示过程中出错: {e}")
    
    finally:
        # 关闭浏览器
        await bot.close_browser()

async def interactive_mode():
    """交互模式"""
    bot = DirectBrowserBot()
    
    try:
        print("=== 交互式浏览器自动化模式 ===")
        print("可用命令:")
        print("- search <关键词>: 智能搜索")
        print("- weather <城市>: 查询天气")
        print("- goto <URL>: 访问网页")
        print("- quit: 退出")
        print()
        
        # 启动浏览器
        if not await bot.start_browser():
            print("❌ 浏览器启动失败")
            return
        
        while True:
            try:
                user_input = input("请输入命令: ").strip()
                
                if user_input.lower() in ['quit', 'exit', '退出']:
                    print("再见！")
                    break
                
                if user_input.startswith('search '):
                    query = user_input[7:]
                    await bot.search_baidu(query)
                    print(f"\n✅ 已在浏览器中搜索: {query}\n")
                
                elif user_input.startswith('weather '):
                    city = user_input[8:] or "北京"
                    result = await bot.get_weather(city)
                    print(f"\n天气信息:\n{result}\n")
                
                elif user_input.startswith('goto '):
                    url = user_input[5:]
                    result = await bot.navigate_to_url(url)
                    print(f"\n页面信息:\n{result}\n")
                
                else:
                    print("未知命令，请重试\n")
                    
            except KeyboardInterrupt:
                print("\n\n程序被用户中断，再见！")
                break
            except Exception as e:
                print(f"发生错误: {str(e)}\n")
    
    finally:
        await bot.close_browser()

if __name__ == "__main__":
    print("选择运行模式:")
    print("1. 演示模式 - 运行预设示例")
    print("2. 交互模式 - 输入自定义指令")
    
    choice = input("请选择 (1 或 2): ").strip()
    
    if choice == "1":
        asyncio.run(demo())
    elif choice == "2":
        asyncio.run(interactive_mode())
    else:
        print("无效选择，运行演示模式...")
        asyncio.run(demo())