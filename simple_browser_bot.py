"""
简化版浏览器自动化示例
适合快速上手和测试 Deep Seek R1 8B 模型的浏览器控制能力
"""

import asyncio
from browser_use import Agent
from langchain_ollama import OllamaLLM
import json

class SimpleBrowserBot:
    """简化的浏览器自动化机器人"""
    
    def __init__(self):
        """初始化机器人"""
        # 配置 Deep Seek R1 8B 模型
        llm = OllamaLLM(
            model="deepseek-r1:8b",
            base_url="http://localhost:11434",
            temperature=0.7
        )
        
        self.agent = Agent(
            task="智能浏览器助手",
            llm=llm
        )
    
    async def quick_search(self, query):
        """快速搜索功能"""
        task = f"在百度搜索'{query}'，获取前3个搜索结果的标题和摘要"
        return await self.agent.run(task)
    
    async def get_weather(self, city="北京"):
        """获取天气信息"""
        task = f"查询{city}的天气预报，包括今天和明天的天气情况"
        return await self.agent.run(task)
    
    async def check_news(self):
        """查看最新新闻"""
        task = "访问新浪新闻或搜狐新闻，获取今日头条新闻（前5条）"
        return await self.agent.run(task)

async def quick_demo():
    """快速演示"""
    bot = SimpleBrowserBot()
    
    print("🤖 Deep Seek R1 浏览器助手启动中...")
    
    # 搜索演示
    print("\n📊 搜索演示...")
    result = await bot.quick_search("Python人工智能")
    print(f"搜索结果: {result}")
    
    # 天气查询
    print("\n🌤️  天气查询...")
    weather = await bot.get_weather("上海")
    print(f"天气信息: {weather}")

if __name__ == "__main__":
    # 快速测试
    asyncio.run(quick_demo())