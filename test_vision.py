#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
视觉功能测试脚本
"""

import asyncio
import os
from deepseek_browser_vision import Gemma3BrowserVisionAI

async def test_basic_functions():
    """测试基本功能"""
    print("🔍 开始测试视觉功能...")
    
    ai = Gemma3BrowserVisionAI()
    
    try:
        # 测试1: 检查模型
        print("📋 检查模型可用性...")
        try:
            if ai.has_vision_model():
                print("✅ 视觉模型可用")
            else:
                print("⚠️  视觉模型未安装，请运行: ollama pull llava")
        except Exception as e:
            print(f"⚠️  检查模型失败: {e}")
        
        # 测试2: 启动浏览器
        print("🚀 启动浏览器...")
        success = await ai.start_browser(headless=True)
        if success:
            print("✅ 浏览器启动成功")
        else:
            print("❌ 浏览器启动失败")
            return
        
        # 测试3: 访问网站
        print("🌐 访问百度首页...")
        await ai.simple_visit("https://www.baidu.com")
        print("✅ 网站访问成功")
        
        # 测试4: 截图功能
        print("📷 测试截图功能...")
        screenshot = await ai.capture_screenshot()
        if screenshot:
            # 保存测试截图
            with open("test_screenshot.png", "wb") as f:
                f.write(screenshot)
            print("✅ 截图保存成功: test_screenshot.png")
        else:
            print("❌ 截图失败")
        
        # 测试5: 页面内容获取
        print("📄 获取页面内容...")
        content = await ai.get_page_content()
        if content.get('title'):
            print(f"✅ 页面标题: {content['title']}")
        else:
            print("❌ 获取页面内容失败")
        
        # 测试6: 视觉分析（如果模型可用）
        if ai.has_vision_model():
            print("👁️  测试视觉分析...")
            try:
                analysis = await ai.analyze_page_visually()
                print(f"✅ 视觉分析成功: {analysis[:100]}...")
            except Exception as e:
                print(f"⚠️  视觉分析失败: {e}")
        
        print("\n🎉 基本功能测试完成！")
        
    except Exception as e:
        print(f"❌ 测试过程中出错: {e}")
    
    finally:
        print("🔒 关闭浏览器...")
        await ai.close_browser()

async def test_vision_commands():
    """测试视觉命令"""
    print("\n🎯 测试视觉相关命令...")
    
    ai = Gemma3BrowserVisionAI()
    
    try:
        await ai.start_browser(headless=True)
        await ai.simple_visit("https://www.baidu.com")
        
        # 测试元素识别
        print("🔍 测试元素识别...")
        result = await ai.find_elements_visually("搜索框")
        print(f"搜索框识别结果: {result[:100]}...")
        
        # 测试操作指导
        print("📋 测试操作指导...")
        guidance = await ai.get_operation_guidance("如何搜索天气信息")
        print(f"操作指导: {guidance[:100]}...")
        
        print("✅ 视觉命令测试完成")
        
    except Exception as e:
        print(f"❌ 视觉命令测试失败: {e}")
    
    finally:
        await ai.close_browser()

if __name__ == "__main__":
    print("=" * 50)
    print("🤖 Gemma3 4B 视觉功能测试")
    print("=" * 50)
    
    # 运行基本功能测试
    asyncio.run(test_basic_functions())
    
    # 运行视觉命令测试
    asyncio.run(test_vision_commands())
    
    print("\n📋 测试完成总结:")
    print("• 如果看到'模型未安装'，请运行: ollama pull llava")
    print("• 如果截图成功，说明基础功能正常")
    print("• 如果视觉分析成功，说明完整功能可用")
    print("• 运行 python deepseek_browser_vision.py 开始使用")