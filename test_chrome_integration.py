#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试系统Chrome浏览器集成功能
"""

import asyncio
import logging
from deepseek_browser_final import Gemma3BrowserAI

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

async def test_system_browser():
    """测试系统浏览器功能"""
    ai_browser = Gemma3BrowserAI()
    
    try:
        print("🌐 测试系统Chrome浏览器集成")
        print("=" * 50)
        
        # 测试系统浏览器
        print("\n📋 选项1: 使用系统Chrome浏览器")
        success = await ai_browser.start_browser(headless=False, use_system_browser=True)
        
        if success:
            print("✅ 系统Chrome浏览器启动成功！")
            
            # 测试访问网站
            print("\n🌐 正在访问百度首页...")
            await ai_browser.simple_visit("https://www.baidu.com")
            
            # 等待用户观察
            input("\n👀 请观察浏览器窗口，确认是否为您的Chrome浏览器。按Enter继续...")
            
            # 测试另一个网站
            print("\n🌐 正在访问GitHub...")
            await ai_browser.simple_visit("https://github.com")
            
            input("\n👀 请观察页面是否正常加载。按Enter继续...")
            
            # 测试截图功能
            print("\n📷 测试截图功能...")
            screenshot_result = await ai_browser.capture_screenshot("system_browser_test.png")
            print(f"📸 {screenshot_result}")
            
        else:
            print("❌ 系统Chrome浏览器启动失败")
            
    except Exception as e:
        print(f"❌ 测试过程中出错: {e}")
    
    finally:
        await ai_browser.close_browser()
        print("\n🔒 浏览器已关闭")

async def test_playwright_browser():
    """测试Playwright内置浏览器"""
    ai_browser = Gemma3BrowserAI()
    
    try:
        print("\n" + "=" * 50)
        print("📋 选项2: 使用Playwright内置Chromium")
        
        success = await ai_browser.start_browser(headless=False, use_system_browser=False)
        
        if success:
            print("✅ Playwright内置Chromium启动成功！")
            
            # 测试访问网站
            print("\n🌐 正在访问百度首页...")
            await ai_browser.simple_visit("https://www.baidu.com")
            
            input("\n👀 请观察浏览器窗口，这应该是Playwright的Chromium。按Enter继续...")
            
        else:
            print("❌ Playwright浏览器启动失败")
            
    except Exception as e:
        print(f"❌ 测试过程中出错: {e}")
    
    finally:
        await ai_browser.close_browser()
        print("🔒 浏览器已关闭")

async def interactive_browser_test():
    """交互式浏览器测试"""
    print("\n🚀 交互式浏览器测试")
    print("=" * 50)
    
    while True:
        print("\n请选择浏览器类型:")
        print("1. 系统Chrome浏览器（推荐）")
        print("2. Playwright内置Chromium")
        print("3. 退出")
        
        choice = input("\n请选择 (1/2/3): ").strip()
        
        if choice == "1":
            await test_system_browser()
        elif choice == "2":
            await test_playwright_browser()
        elif choice == "3":
            print("👋 退出测试")
            break
        else:
            print("❌ 无效选择，请重新输入")

if __name__ == "__main__":
    print("🧪 Chrome浏览器集成测试工具")
    print("本工具将帮助您测试系统Chrome浏览器和Playwright内置浏览器的区别")
    
    asyncio.run(interactive_browser_test())