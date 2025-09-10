#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
视觉功能安装和配置脚本
帮助用户快速设置Gemma3 4B浏览器AI的视觉功能
"""

import subprocess
import sys
import os
import asyncio
import requests

def run_command(command, description):
    """执行命令并显示进度"""
    print(f"\n🔧 {description}...")
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ {description} 完成")
            return True
        else:
            print(f"❌ {description} 失败: {result.stderr}")
            return False
    except Exception as e:
        print(f"❌ {description} 异常: {e}")
        return False

def check_ollama_service():
    """检查Ollama服务是否运行"""
    try:
        response = requests.get("http://localhost:11434/api/tags", timeout=5)
        return response.status_code == 200
    except:
        return False

def install_dependencies():
    """安装Python依赖"""
    print("📦 开始安装Python依赖...")
    
    dependencies = [
        "pip install --upgrade pip",
        "pip install playwright>=1.40.0",
        "pip install ollama>=0.1.0", 
        "pip install Pillow>=10.0.0",
        "pip install opencv-python>=4.8.0",
        "pip install numpy>=1.24.0",
        "pip install aiohttp>=3.9.0"
    ]
    
    for dep in dependencies:
        if not run_command(dep, f"安装 {dep.split()[-1]}"):
            return False
    
    # 安装Playwright浏览器
    if not run_command("playwright install chromium", "安装Chromium浏览器"):
        return False
    
    return True

def setup_ollama_models():
    """设置Ollama模型"""
    print("\n🤖 开始设置AI模型...")
    
    if not check_ollama_service():
        print("❌ Ollama服务未运行，请先启动Ollama服务:")
        print("   Windows: 下载并安装 Ollama for Windows")
        print("   启动命令: ollama serve")
        return False
    
    models = [
        ("gemma3:4b", "Gemma3 4B 文本模型"),
        ("llava:latest", "LLaVA 视觉模型")
    ]
    
    for model, description in models:
        print(f"\n📥 下载 {description}...")
        if not run_command(f"ollama pull {model}", f"下载 {model}"):
            print(f"⚠️  {model} 下载失败，请手动执行: ollama pull {model}")
    
    return True

def create_demo_script():
    """创建演示脚本"""
    demo_script = '''#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
视觉功能快速演示脚本
"""

import asyncio
from deepseek_browser_vision import Gemma3BrowserVisionAI

async def quick_demo():
    """快速演示视觉功能"""
    ai = Gemma3BrowserVisionAI()
    
    try:
        print("🚀 启动浏览器...")
        await ai.start_browser()
        
        print("🌐 访问百度首页...")
        await ai.simple_visit("https://www.baidu.com")
        
        print("📊 进行视觉分析...")
        analysis = await ai.analyze_page_visually()
        print(f"\\n视觉分析结果:\\n{analysis}")
        
        print("\\n🎯 查找搜索框...")
        search_box = await ai.find_elements_visually("搜索框")
        print(f"\\n搜索框识别结果:\\n{search_box}")
        
    except Exception as e:
        print(f"❌ 演示失败: {e}")
    finally:
        await ai.close_browser()

if __name__ == "__main__":
    asyncio.run(quick_demo())
'''
    
    with open("vision_demo.py", "w", encoding="utf-8") as f:
        f.write(demo_script)
    
    print("✅ 创建演示脚本: vision_demo.py")

def main():
    """主安装流程"""
    print("=" * 60)
    print("🤖 Gemma3 4B 浏览器AI 视觉功能安装器")
    print("=" * 60)
    
    # 检查Python版本
    if sys.version_info < (3, 8):
        print("❌ 需要Python 3.8或更高版本")
        sys.exit(1)
    
    print(f"✅ Python版本: {sys.version}")
    
    # 安装依赖
    if not install_dependencies():
        print("❌ 依赖安装失败，请检查网络连接并重试")
        sys.exit(1)
    
    # 设置模型
    if not setup_ollama_models():
        print("⚠️  模型设置失败，请手动配置Ollama模型")
    
    # 创建演示脚本
    create_demo_script()
    
    print("\n" + "=" * 60)
    print("🎉 视觉功能安装完成！")
    print("=" * 60)
    print("\n📋 后续步骤:")
    print("1. 确保Ollama服务正在运行: ollama serve")
    print("2. 运行视觉版本: python deepseek_browser_vision.py")
    print("3. 运行快速演示: python vision_demo.py")
    print("\n💡 主要视觉功能:")
    print("• 页面截图和视觉分析")
    print("• 智能元素识别")
    print("• 视觉操作指导")
    print("• 基于描述的智能点击")
    print("• 视觉搜索结果分析")
    
    print("\n🔗 有用的命令:")
    print("• vision: 分析当前页面")
    print("• find <描述>: 找到页面元素")
    print("• vclick <描述>: 智能点击")
    print("• vsearch <关键词>: 视觉搜索")

if __name__ == "__main__":
    main()