#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
vclick智能点击功能演示
展示如何使用vclick命令进行各种网页元素的智能点击
"""

import asyncio
from deepseek_browser_vision import Gemma3BrowserVisionAI

async def vclick_demo():
    """vclick功能完整演示"""
    print("🎯 vclick智能点击功能演示")
    print("=" * 50)
    
    ai = Gemma3BrowserVisionAI()
    
    try:
        # 启动浏览器
        print("🚀 启动浏览器...")
        if not await ai.start_browser(headless=False, use_system_browser=True):
            print("❌ 浏览器启动失败")
            return
        
        print("✅ 浏览器启动成功！\n")
        
        # 演示1: 访问百度并点击搜索框
        print("📍 演示1: 百度搜索框点击")
        print("-" * 30)
        await ai.simple_visit("https://www.baidu.com")
        await asyncio.sleep(2)
        
        print("🎯 使用vclick点击搜索框...")
        result = await ai.smart_click_by_description("搜索框")
        print(f"结果: {result}\n")
        
        await asyncio.sleep(2)
        
        # 演示2: 点击搜索按钮
        print("📍 演示2: 点击搜索按钮")
        print("-" * 30)
        print("🎯 使用vclick点击'百度一下'按钮...")
        result = await ai.smart_click_by_description("百度一下")
        print(f"结果: {result}\n")
        
        await asyncio.sleep(3)
        
        # 演示3: 访问B站并测试不同的点击方式
        print("📍 演示3: B站元素点击")
        print("-" * 30)
        await ai.simple_visit("https://www.bilibili.com")
        await asyncio.sleep(3)
        
        # 尝试点击B站搜索框
        print("🎯 使用vclick点击B站搜索框...")
        result = await ai.smart_click_by_description("搜索")
        print(f"结果: {result}\n")
        
        await asyncio.sleep(2)
        
        # 演示4: 使用enhanced_find_and_click方法
        print("📍 演示4: 增强版搜索框点击")
        print("-" * 30)
        print("🎯 使用增强版方法点击搜索框...")
        result = await ai.enhanced_find_and_click("search_box")
        print(f"结果: {result}\n")
        
        # 演示5: 获取页面建议
        print("📍 演示5: 获取页面元素建议")
        print("-" * 30)
        print("💡 获取当前页面可点击元素建议...")
        suggestions = await ai._get_click_suggestions()
        print(f"建议: {suggestions}\n")
        
        print("🎉 vclick功能演示完成！")
        print("\n📝 总结:")
        print("- vclick命令可以智能识别并点击网页元素")
        print("- 支持多种匹配策略：文本、属性、选择器")
        print("- 提供详细的执行日志和错误诊断")
        print("- 支持特定网站的优化选择器")
        
        input("\n按Enter键关闭浏览器...")
        
    except Exception as e:
        print(f"❌ 演示过程中出错: {e}")
    
    finally:
        await ai.close_browser()
        print("🔒 浏览器已关闭")

async def interactive_vclick_tutorial():
    """交互式vclick教程"""
    print("🎓 vclick交互式教程")
    print("=" * 50)
    
    ai = Gemma3BrowserVisionAI()
    
    try:
        # 启动浏览器
        if not await ai.start_browser(headless=False, use_system_browser=True):
            print("❌ 浏览器启动失败")
            return
        
        print("✅ 浏览器启动成功！")
        print("\n📚 vclick命令教程:")
        print("1. 基本语法: vclick <元素描述>")
        print("2. 支持的描述类型:")
        print("   - 按钮文字: vclick 登录")
        print("   - 输入框: vclick 搜索框")
        print("   - 链接文字: vclick 更多")
        print("   - 占位符: vclick 请输入搜索关键词")
        print()
        
        # 提供练习机会
        practice_sites = [
            ("百度", "https://www.baidu.com", ["搜索框", "百度一下", "新闻", "图片"]),
            ("哔哩哔哩", "https://www.bilibili.com", ["搜索", "首页", "动画", "番剧"]),
        ]
        
        for site_name, url, elements in practice_sites:
            print(f"🌐 练习网站: {site_name}")
            print(f"📍 访问: {url}")
            
            choice = input(f"是否访问{site_name}进行练习? (y/n): ").strip().lower()
            if choice != 'y':
                continue
                
            await ai.simple_visit(url)
            await asyncio.sleep(3)
            
            print(f"\n💡 {site_name}可以尝试的vclick命令:")
            for element in elements:
                print(f"   vclick {element}")
            
            print("\n🎯 现在你可以尝试输入vclick命令:")
            print("(输入 'next' 继续下一个网站，'quit' 退出)")
            
            while True:
                user_input = input("vclick命令 > ").strip()
                
                if user_input.lower() == 'next':
                    break
                elif user_input.lower() == 'quit':
                    return
                elif user_input.startswith('vclick '):
                    element = user_input[7:]
                    print(f"\n🖱️ 正在点击: {element}")
                    result = await ai.smart_click_by_description(element)
                    print(f"结果: {result}\n")
                    await asyncio.sleep(1)
                else:
                    print("请输入以'vclick '开头的命令")
        
        print("\n🎉 教程完成！你已经掌握了vclick命令的基本使用方法。")
        
    except Exception as e:
        print(f"❌ 教程过程中出错: {e}")
    
    finally:
        await ai.close_browser()

if __name__ == "__main__":
    print("🎯 vclick智能点击功能")
    print("=" * 40)
    print("选择模式:")
    print("1. 自动演示模式")
    print("2. 交互式教程模式")
    
    choice = input("\n请选择 (1 或 2): ").strip()
    
    if choice == "1":
        print("\n🎭 启动自动演示模式...")
        asyncio.run(vclick_demo())
    elif choice == "2":
        print("\n🎓 启动交互式教程模式...")
        asyncio.run(interactive_vclick_tutorial())
    else:
        print("\n❌ 无效选择，启动自动演示模式...")
        asyncio.run(vclick_demo())