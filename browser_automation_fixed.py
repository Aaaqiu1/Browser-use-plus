"""
修复版本 - 使用OpenAI兼容API与Deep Seek R1 8B模型进行浏览器自动化
避免LangChain兼容性问题
"""

import asyncio
from browser_use import Agent
import logging

# 设置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class DeepSeekBrowserAgent:
    """使用 Deep Seek R1 8B 模型的浏览器自动化代理（OpenAI兼容模式）"""
    
    def __init__(self):
        """初始化浏览器代理"""
        # 使用OpenAI兼容的配置方式
        # Ollama提供OpenAI兼容的API端点
        try:
            from openai import OpenAI
            
            # 配置OpenAI客户端连接到Ollama
            client = OpenAI(
                base_url="http://localhost:11434/v1",  # Ollama的OpenAI兼容端点
                api_key="ollama",  # Ollama不需要真实的API密钥
            )
            
            # 创建browser-use代理
            self.agent = Agent(
                task="浏览器自动化助手",
                llm=client,  # 直接传入OpenAI客户端
                model_name="deepseek-r1:8b",  # 指定模型名称
                use_vision=True,
                save_conversation_path="./browser_conversation.json"
            )
            
        except ImportError:
            logger.error("需要安装openai包: pip install openai")
            raise
        except Exception as e:
            logger.error(f"初始化失败: {e}")
            logger.info("请确保:")
            logger.info("1. Ollama服务正在运行 (ollama serve)")
            logger.info("2. Deep Seek R1 8B模型已下载")
            logger.info("3. 端口11434未被占用")
            raise
    
    async def search_and_extract_info(self, search_query: str, target_website: str = None):
        """搜索信息并提取内容"""
        try:
            if target_website:
                task = f"访问 {target_website} 网站，搜索 '{search_query}' 相关信息，并提取主要内容"
            else:
                task = f"在百度搜索 '{search_query}'，找到相关信息并总结主要内容"
            
            logger.info(f"开始执行任务: {task}")
            result = await self.agent.run(task)
            logger.info("任务执行完成")
            return result
            
        except Exception as e:
            logger.error(f"执行搜索任务时出错: {str(e)}")
            return None
    
    async def quick_search(self, query):
        """快速搜索功能"""
        task = f"在百度搜索'{query}'，获取前3个搜索结果的标题和摘要"
        return await self.agent.run(task)
    
    async def get_weather(self, city="北京"):
        """获取天气信息"""
        task = f"搜索{city}的天气预报，包括今天和明天的天气情况"
        return await self.agent.run(task)
    
    async def navigate_and_interact(self, instructions: str):
        """根据自然语言指令进行浏览器操作"""
        try:
            logger.info(f"开始执行指令: {instructions}")
            result = await self.agent.run(instructions)
            logger.info("指令执行完成")
            return result
        except Exception as e:
            logger.error(f"执行指令时出错: {str(e)}")
            return None

async def quick_demo():
    """快速演示"""
    try:
        print("🤖 Deep Seek R1 浏览器助手启动中...")
        bot = DeepSeekBrowserAgent()
        
        print("\n📊 搜索演示...")
        result = await bot.quick_search("Python人工智能")
        print(f"搜索结果: {result}")
        
        print("\n🌤️  天气查询...")
        weather = await bot.get_weather("上海")
        print(f"天气信息: {weather}")
        
    except Exception as e:
        print(f"❌ 演示失败: {e}")
        print("\n🔧 故障排除:")
        print("1. 检查Ollama服务: ollama serve")
        print("2. 确认模型存在: ollama list")
        print("3. 测试模型: ollama run deepseek-r1:8b")

def run_interactive_mode():
    """交互模式"""
    
    async def interactive_session():
        try:
            bot = DeepSeekBrowserAgent()
            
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
                    result = await bot.navigate_and_interact(user_input)
                    
                    if result:
                        print(f"执行结果: {result}\n")
                    else:
                        print("执行失败，请检查指令或网络连接\n")
                        
                except KeyboardInterrupt:
                    print("\n\n程序被用户中断，再见！")
                    break
                except Exception as e:
                    print(f"发生错误: {str(e)}\n")
        
        except Exception as e:
            print(f"❌ 初始化失败: {e}")
            print("\n🔧 故障排除:")
            print("1. 安装依赖: pip install openai")
            print("2. 启动Ollama: ollama serve")
            print("3. 下载模型: ollama pull deepseek-r1:8b")
    
    asyncio.run(interactive_session())

if __name__ == "__main__":
    print("选择运行模式:")
    print("1. 演示模式 - 运行预设示例")
    print("2. 交互模式 - 输入自定义指令")
    
    choice = input("请选择 (1 或 2): ").strip()
    
    if choice == "1":
        asyncio.run(quick_demo())
    elif choice == "2":
        run_interactive_mode()
    else:
        print("无效选择，运行演示模式...")
        asyncio.run(quick_demo())