#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gemma3 4B 浏览器自动化 - 简化演示版本
不依赖视觉模型，专注展示基础功能
"""

import asyncio
import logging
from deepseek_browser_final import Gemma3BrowserAI

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

async def demo_basic_functions():
    """演示基础功能"""
    ai_browser = Gemma3BrowserAI()
    
    try:
        print("🤖 Gemma3 4B 浏览器AI助手启动中...")
        
        # 询问用户想使用哪种浏览器
        print("\n请选择浏览器类型:")
        print("1. 系统Chrome浏览器（推荐）")
        print("2. Playwright内置Chromium")
        
        browser_choice = input("请选择 (1 或 2, 默认为1): ").strip() or "1"
        use_system_browser = browser_choice == "1"
        
        # 启动浏览器
        if not await ai_browser.start_browser(headless=False, use_system_browser=use_system_browser):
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
        
        print("📷 截图功能演示...")
        screenshot_result = await ai_browser.capture_screenshot("demo_screenshot.png")
        print(f"截图结果: {screenshot_result}\n")
        
        print("✅ 基础功能演示完成！")
        
    except Exception as e:
        print(f"❌ 演示过程中出错: {e}")
    
    finally:
        await ai_browser.close_browser()

async def interactive_basic_mode():
    """基础交互模式"""
    ai_browser = Gemma3BrowserAI()
    
    try:
        print("=== Gemma3 4B 交互式浏览器AI ===")
        print("可用命令:")
        print("- search <关键词>: 在浏览器中搜索")
        print("- weather <城市>: 查询天气信息") 
        print("- visit <URL>: 访问网站")
        print("- analysis: 分析当前页面内容")
        print("- ask <问题>: 基于当前页面回答问题")
        print("- screenshot: 捕获当前页面截图")
        print("- quit: 退出")
        print()
        
        # 启动浏览器
        browser_choice = input("请选择浏览器类型 (1-系统Chrome, 2-Playwright, 默认为1): ").strip() or "1"
        use_system_browser = browser_choice == "1"
        
        if not await ai_browser.start_browser(headless=False, use_system_browser=use_system_browser):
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
                    result = await ai_browser.smart_search(query)
                    print(f"\n📊 搜索分析结果:\n{result}\n")
                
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
                
                elif user_input == 'screenshot':
                    print(f"\n📷 正在捕获截图...")
                    result = await ai_browser.capture_screenshot()
                    print(f"\n{result}\n")
                
                elif user_input:
                    print("❓ 未知命令，请使用 search/weather/visit/analysis/ask/screenshot 或 quit")
                    
            except KeyboardInterrupt:
                print("\n\n👋 程序被用户中断，再见！")
                break
            except Exception as e:
                print(f"❌ 发生错误: {str(e)}\n")
    
    finally:
        await ai_browser.close_browser()

if __name__ == "__main__":
    print("🚀 Gemma3 4B 浏览器AI助手（基础版）")
    print("=" * 50)
    print("选择运行模式:")
    print("1. 演示模式 - 运行预设示例")
    print("2. 交互模式 - 自定义指令操作")
    
    choice = input("\n请选择 (1 或 2): ").strip()
    
    if choice == "1":
        print("\n🎭 启动演示模式...")
        asyncio.run(demo_basic_functions())
    elif choice == "2":
        print("\n💬 启动交互模式...")
        asyncio.run(interactive_basic_mode())
    else:
        print("\n❌ 无效选择，启动演示模式...")
        asyncio.run(demo_basic_functions())