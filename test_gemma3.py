#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gemma3 4B模型测试脚本
验证模型是否正确安装和配置
"""

import asyncio
import ollama
from deepseek_browser_final import Gemma3BrowserAI

def test_ollama_connection():
    """测试Ollama连接"""
    print("🔗 测试Ollama连接...")
    try:
        models = ollama.list()
        print("✅ Ollama服务连接成功")
        
        model_names = [model.model for model in models.models]
        print(f"📋 可用模型: {model_names}")
        
        # 检查Gemma3模型
        gemma_models = [m for m in model_names if 'gemma' in m.lower()]
        if gemma_models:
            print(f"✅ 找到Gemma模型: {gemma_models}")
            return gemma_models[0]
        else:
            print("❌ 未找到Gemma模型")
            print("💡 建议安装: ollama pull gemma3:4b")
            return None
            
    except Exception as e:
        print(f"❌ Ollama连接失败: {e}")
        print("💡 请确保Ollama服务正在运行: ollama serve")
        return None

def test_model_chat(model_name):
    """测试模型对话功能"""
    print(f"\n💬 测试模型对话功能: {model_name}")
    try:
        response = ollama.chat(
            model=model_name,
            messages=[{
                'role': 'user', 
                'content': '你好，请简单介绍一下你的能力。用中文回答，不超过50字。'
            }],
            options={
                'temperature': 0.7,
                'num_predict': 100
            }
        )
        
        answer = response['message']['content']
        print(f"✅ 模型响应成功")
        print(f"📝 模型回答: {answer}")
        return True
        
    except Exception as e:
        print(f"❌ 模型对话失败: {e}")
        return False

async def test_browser_integration():
    """测试浏览器集成"""
    print("\n🌐 测试浏览器集成...")
    
    ai = Gemma3BrowserAI()
    
    try:
        # 测试浏览器启动
        success = await ai.start_browser(headless=True)
        if not success:
            print("❌ 浏览器启动失败")
            return False
        
        print("✅ 浏览器启动成功")
        
        # 测试简单AI调用
        response = ai.call_ai("请说'测试成功'")
        print(f"✅ AI集成测试: {response[:50]}...")
        
        return True
        
    except Exception as e:
        print(f"❌ 浏览器集成测试失败: {e}")
        return False
        
    finally:
        await ai.close_browser()

async def main():
    """主测试流程"""
    print("=" * 60)
    print("🤖 Gemma3 4B浏览器AI测试")
    print("=" * 60)
    
    # 测试1: Ollama连接
    model_name = test_ollama_connection()
    if not model_name:
        print("\n❌ 基础环境测试失败，请先安装和配置Ollama及Gemma模型")
        return
    
    # 测试2: 模型对话
    chat_success = test_model_chat(model_name)
    if not chat_success:
        print("\n❌ 模型对话测试失败")
        return
    
    # 测试3: 浏览器集成
    browser_success = await test_browser_integration()
    if not browser_success:
        print("\n❌ 浏览器集成测试失败")
        return
    
    print("\n" + "=" * 60)
    print("🎉 所有测试通过！Gemma3 4B浏览器AI准备就绪")
    print("=" * 60)
    print("\n🚀 现在可以运行:")
    print("• python deepseek_browser_final.py - 基础版本")
    print("• python deepseek_browser_vision.py - 视觉增强版本")
    print("• python test_vision.py - 功能测试")

if __name__ == "__main__":
    asyncio.run(main())