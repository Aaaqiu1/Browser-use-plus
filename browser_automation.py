"""
浏览器自动化操作 - 使用 Deep Seek R1 8B 模型和 browser-use 库
这个脚本演示如何使用 ollama 上的 Deep Seek R1 8B 模型来控制浏览器进行自动化操作
"""

import asyncio
from browser_use import Agent
from langchain_ollama import OllamaLLM
import logging

# 设置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class DeepSeekBrowserAgent:
    """使用 Deep Seek R1 8B 模型的浏览器自动化代理"""
    
    def __init__(self):
        """初始化浏览器代理"""
        # 配置 Deep Seek R1 8B 模型
        # 注意：确保你的 ollama 服务正在运行，并且已经下载了 deepseek-r1:8b 模型
        llm = OllamaLLM(
            model="deepseek-r1:8b",
            base_url="http://localhost:11434",
            temperature=0.7
        )
        
        # 创建 browser-use 代理
        self.agent = Agent(
            task="浏览器自动化助手",
            llm=llm,
            use_vision=True,  # 启用视觉功能
            save_conversation_path="./browser_conversation.json"  # 保存对话历史
        )
    
    async def search_and_extract_info(self, search_query: str, target_website: str = None):
        """
        搜索信息并提取内容
        
        Args:
            search_query: 搜索查询
            target_website: 目标网站（可选）
        """
        try:
            if target_website:
                task = f"访问 {target_website} 网站，搜索 '{search_query}' 相关信息，并提取主要内容"
            else:
                task = f"在百度或Google搜索 '{search_query}'，找到相关信息并总结主要内容"
            
            logger.info(f"开始执行任务: {task}")
            
            # 执行浏览器自动化任务
            result = await self.agent.run(task)
            
            logger.info("任务执行完成")
            return result
            
        except Exception as e:
            logger.error(f"执行搜索任务时出错: {str(e)}")
            return None
    
    async def fill_form_and_submit(self, url: str, form_data: dict):
        """
        填写表单并提交
        
        Args:
            url: 表单页面URL
            form_data: 表单数据字典
        """
        try:
            form_fields = ", ".join([f"{key}: {value}" for key, value in form_data.items()])
            task = f"访问 {url}，找到表单并填写以下信息：{form_fields}，然后提交表单"
            
            logger.info(f"开始填写表单: {url}")
            
            result = await self.agent.run(task)
            
            logger.info("表单填写完成")
            return result
            
        except Exception as e:
            logger.error(f"填写表单时出错: {str(e)}")
            return None
    
    async def extract_data_from_page(self, url: str, data_description: str):
        """
        从网页提取特定数据
        
        Args:
            url: 目标网页URL
            data_description: 要提取的数据描述
        """
        try:
            task = f"访问 {url}，提取页面中的 {data_description}，并整理成结构化格式"
            
            logger.info(f"开始提取数据: {url}")
            
            result = await self.agent.run(task)
            
            logger.info("数据提取完成")
            return result
            
        except Exception as e:
            logger.error(f"提取数据时出错: {str(e)}")
            return None
    
    async def navigate_and_interact(self, instructions: str):
        """
        根据自然语言指令进行浏览器操作
        
        Args:
            instructions: 自然语言操作指令
        """
        try:
            logger.info(f"开始执行指令: {instructions}")
            
            result = await self.agent.run(instructions)
            
            logger.info("指令执行完成")
            return result
            
        except Exception as e:
            logger.error(f"执行指令时出错: {str(e)}")
            return None

async def main():
    """主函数 - 演示各种浏览器自动化操作"""
    
    # 创建浏览器代理实例
    browser_agent = DeepSeekBrowserAgent()
    
    print("=== Deep Seek R1 8B 浏览器自动化演示 ===\n")
    
    # 示例1: 搜索信息
    print("1. 搜索信息示例...")
    search_result = await browser_agent.search_and_extract_info(
        search_query="Python 浏览器自动化最佳实践",
        target_website="https://www.python.org"
    )
    if search_result:
        print(f"搜索结果: {search_result}\n")
    
    # 示例2: 提取网页数据
    print("2. 提取网页数据示例...")
    data_result = await browser_agent.extract_data_from_page(
        url="https://news.ycombinator.com",
        data_description="前10条新闻标题和链接"
    )
    if data_result:
        print(f"提取的数据: {data_result}\n")
    
    # 示例3: 自定义浏览器操作
    print("3. 自定义操作示例...")
    custom_result = await browser_agent.navigate_and_interact(
        "打开百度首页，搜索'人工智能发展趋势'，点击第一个搜索结果并阅读摘要"
    )
    if custom_result:
        print(f"操作结果: {custom_result}\n")

def run_interactive_mode():
    """交互模式 - 允许用户输入自定义指令"""
    
    async def interactive_session():
        browser_agent = DeepSeekBrowserAgent()
        
        print("=== 交互式浏览器自动化模式 ===")
        print("输入你的浏览器操作指令，输入 'quit' 退出\n")
        
        while True:
            try:
                user_input = input("请输入操作指令: ").strip()
                
                if user_input.lower() in ['quit', 'exit', '退出']:
                    print("再见！")
                    break
                
                if not user_input:
                    continue
                
                print(f"\n正在执行: {user_input}")
                result = await browser_agent.navigate_and_interact(user_input)
                
                if result:
                    print(f"执行结果: {result}\n")
                else:
                    print("执行失败，请检查指令或网络连接\n")
                    
            except KeyboardInterrupt:
                print("\n\n程序被用户中断，再见！")
                break
            except Exception as e:
                print(f"发生错误: {str(e)}\n")
    
    # 运行异步交互会话
    asyncio.run(interactive_session())

if __name__ == "__main__":
    print("选择运行模式:")
    print("1. 演示模式 - 运行预设示例")
    print("2. 交互模式 - 输入自定义指令")
    
    choice = input("请选择 (1 或 2): ").strip()
    
    if choice == "1":
        # 运行演示模式
        asyncio.run(main())
    elif choice == "2":
        # 运行交互模式
        run_interactive_mode()
    else:
        print("无效选择，运行演示模式...")
        asyncio.run(main())