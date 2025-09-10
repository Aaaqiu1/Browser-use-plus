2#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
vinput智能文本输入功能演示
展示如何使用vinput命令进行各种网页文本输入操作
"""

import asyncio
from deepseek_browser_vision import Gemma3BrowserVisionAI

async def vinput_demo():
    """vinput功能完整演示"""
    print("📝 vinput智能文本输入功能演示")
    print("=" * 50)
    
    ai = Gemma3BrowserVisionAI()
    
    try:
        # 启动浏览器
        print("🚀 启动浏览器...")
        if not await ai.start_browser(headless=False, use_system_browser=True):
            print("❌ 浏览器启动失败")
            return
        
        print("✅ 浏览器启动成功！\n")
        
        # 演示1: 百度搜索文本输入
        print("📍 演示1: 百度搜索文本输入")
        print("-" * 30)
        await ai.simple_visit("https://www.baidu.com")
        await asyncio.sleep(2)
        
        print("📝 使用vinput在搜索框输入文本...")
        result = await ai.fill_input_by_description("搜索框", "Python机器学习教程")
        print(f"结果: {result}\n")
        
        await asyncio.sleep(2)
        
        # 演示2: 智能搜索流程
        print("📍 演示2: 智能搜索完整流程")
        print("-" * 30)
        print("🚀 使用smartsearch执行一键搜索...")
        result = await ai.smart_fill_and_submit("人工智能发展趋势")
        print(f"结果: {result}\n")
        
        await asyncio.sleep(3)
        
        # 演示3: B站搜索
        print("📍 演示3: B站搜索文本输入")
        print("-" * 30)
        await ai.simple_visit("https://www.bilibili.com")
        await asyncio.sleep(3)
        
        print("📝 在B站搜索框输入视频关键词...")
        result = await ai.fill_input_by_description("搜索", "编程入门教程")
        print(f"结果: {result}\n")
        
        await asyncio.sleep(2)
        
        # 演示4: 获取输入框建议
        print("📍 演示4: 获取页面输入框建议")
        print("-" * 30)
        print("💡 分析当前页面的输入框...")
        suggestions = await ai._get_input_suggestions()
        print(f"建议: {suggestions}\n")
        
        print("🎉 vinput功能演示完成！")
        print("\n📝 总结:")
        print("- vinput命令可以智能识别并填入文本到输入框")
        print("- 支持多种输入框类型：搜索框、用户名、密码、邮箱等")
        print("- smartsearch提供一键搜索功能")
        print("- inputhelp可以获取页面输入框建议")
        
        input("\n按Enter键关闭浏览器...")
        
    except Exception as e:
        print(f"❌ 演示过程中出错: {e}")
    
    finally:
        await ai.close_browser()
        print("🔒 浏览器已关闭")

async def interactive_vinput_tutorial():
    """交互式vinput教程"""
    print("🎓 vinput交互式教程")
    print("=" * 50)
    
    ai = Gemma3BrowserVisionAI()
    
    try:
        # 启动浏览器
        if not await ai.start_browser(headless=False, use_system_browser=True):
            print("❌ 浏览器启动失败")
            return
        
        print("✅ 浏览器启动成功！")
        print("\n📚 vinput命令教程:")
        print("1. 基本语法: vinput <元素描述> <输入文本>")
        print("2. 支持的输入类型:")
        print("   - 搜索框: vinput 搜索框 关键词")
        print("   - 用户名: vinput 用户名 username")
        print("   - 密码: vinput 密码 password")
        print("   - 邮箱: vinput 邮箱 email@example.com")
        print("3. 智能搜索: smartsearch 关键词")
        print()
        
        # 提供练习机会
        practice_scenarios = [
            {
                "name": "百度搜索",
                "url": "https://www.baidu.com",
                "inputs": [
                    ("搜索框", "Python教程"),
                    ("搜索框", "机器学习"),
                    ("搜索框", "人工智能")
                ]
            },
            {
                "name": "B站视频",
                "url": "https://www.bilibili.com", 
                "inputs": [
                    ("搜索", "编程教程"),
                    ("搜索", "技术分享"),
                    ("搜索", "学习视频")
                ]
            }
        ]
        
        for scenario in practice_scenarios:
            print(f"🌐 练习场景: {scenario['name']}")
            print(f"📍 访问: {scenario['url']}")
            
            choice = input(f"是否访问{scenario['name']}进行练习? (y/n): ").strip().lower()
            if choice != 'y':
                continue
                
            await ai.simple_visit(scenario['url'])
            await asyncio.sleep(3)
            
            # 获取输入建议
            print(f"\n💡 {scenario['name']}页面输入框建议:")
            suggestions = await ai._get_input_suggestions()
            print(suggestions)
            
            print(f"\n💡 {scenario['name']}可以尝试的vinput命令:")
            for element, text in scenario['inputs']:
                print(f"   vinput {element} {text}")
            
            print(f"\n🚀 或者使用smartsearch一键搜索:")
            print(f"   smartsearch Python教程")
            
            print("\n🎯 现在你可以尝试输入vinput命令:")
            print("(输入 'next' 继续下一个场景，'quit' 退出)")
            
            while True:
                user_input = input("vinput命令 > ").strip()
                
                if user_input.lower() == 'next':
                    break
                elif user_input.lower() == 'quit':
                    return
                elif user_input.startswith('vinput '):
                    parts = user_input[7:].split(' ', 1)
                    if len(parts) >= 2:
                        element, text = parts[0], parts[1]
                        print(f"\n📝 正在输入: '{text}' 到 '{element}'")
                        result = await ai.fill_input_by_description(element, text)
                        print(f"结果: {result}\n")
                        await asyncio.sleep(1)
                    else:
                        print("请使用格式: vinput <元素描述> <输入文本>")
                elif user_input.startswith('smartsearch '):
                    search_text = user_input[12:]
                    print(f"\n🚀 正在智能搜索: {search_text}")
                    result = await ai.smart_fill_and_submit(search_text)
                    print(f"结果: {result}\n")
                    await asyncio.sleep(2)
                elif user_input == 'inputhelp':
                    suggestions = await ai._get_input_suggestions()
                    print(f"\n{suggestions}\n")
                else:
                    print("请输入以'vinput '或'smartsearch '开头的命令，或输入'inputhelp'获取建议")
        
        print("\n🎉 教程完成！你已经掌握了vinput命令的基本使用方法。")
        
    except Exception as e:
        print(f"❌ 教程过程中出错: {e}")
    
    finally:
        await ai.close_browser()

if __name__ == "__main__":
    print("📝 vinput智能文本输入功能")
    print("=" * 40)
    print("选择模式:")
    print("1. 自动演示模式")
    print("2. 交互式教程模式")
    
    choice = input("\n请选择 (1 或 2): ").strip()
    
    if choice == "1":
        print("\n🎭 启动自动演示模式...")
        asyncio.run(vinput_demo())
    elif choice == "2":
        print("\n🎓 启动交互式教程模式...")
        asyncio.run(interactive_vinput_tutorial())
    else:
        print("\n❌ 无效选择，启动自动演示模式...")
        asyncio.run(vinput_demo())