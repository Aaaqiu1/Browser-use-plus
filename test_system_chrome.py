#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
快速测试系统Chrome浏览器功能
"""

import asyncio
from deepseek_browser_final import Gemma3BrowserAI

async def quick_test():
    """快速测试系统Chrome"""
    print("🚀 启动系统Chrome浏览器测试...")
    
    ai = Gemma3BrowserAI()
    
    try:
        # 启动系统Chrome浏览器
        success = await ai.start_browser(headless=False, use_system_browser=True)
        
        if success:
            print("✅ 系统Chrome浏览器启动成功！")
            print("👀 请检查是否打开了您的Chrome浏览器")
            
            # 访问测试网站
            print("\n🌐 正在访问百度首页...")
            await ai.simple_visit("https://www.baidu.com")
            
            print("\n✅ 测试完成！您现在使用的是系统默认的Chrome浏览器。")
            print("📝 注意：这个浏览器窗口由程序控制，但使用的是您系统安装的Chrome。")
            
            # 等待用户观察
            input("\n按Enter键关闭浏览器...")
            
        else:
            print("❌ 系统Chrome浏览器启动失败")
            print("💡 将尝试使用Playwright内置浏览器...")
            
            success = await ai.start_browser(headless=False, use_system_browser=False)
            if success:
                print("✅ Playwright内置浏览器启动成功")
                await ai.simple_visit("https://www.baidu.com")
                input("按Enter键关闭浏览器...")
    
    except Exception as e:
        print(f"❌ 测试失败: {e}")
    
    finally:
        await ai.close_browser()
        print("🔒 浏览器已关闭")

if __name__ == "__main__":
    asyncio.run(quick_test())