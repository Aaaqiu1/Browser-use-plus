#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试浏览器版本和User-Agent配置
"""

import asyncio
from deepseek_browser_final import Gemma3BrowserAI

async def test_browser_version():
    """测试浏览器版本检测"""
    print("🧪 测试浏览器版本和兼容性")
    print("=" * 50)
    
    ai = Gemma3BrowserAI()
    
    try:
        # 启动浏览器
        print("🚀 启动系统Chrome浏览器...")
        success = await ai.start_browser(headless=False, use_system_browser=True)
        
        if not success:
            print("❌ 浏览器启动失败")
            return
        
        print("✅ 浏览器启动成功")
        
        # 测试User-Agent
        print("\n🔍 检查User-Agent...")
        user_agent = await ai.page.evaluate("() => navigator.userAgent")
        print(f"User-Agent: {user_agent}")
        
        # 测试一些需要版本检测的网站
        test_sites = [
            ("https://www.whatismybrowser.com/", "浏览器检测网站"),
            ("https://modernizr.com/", "现代化特性检测"),
            ("https://html5test.com/", "HTML5兼容性测试"),
            ("https://www.bilibili.com/", "B站（可能有版本要求）")
        ]
        
        for url, description in test_sites:
            print(f"\n🌐 访问 {description}: {url}")
            try:
                await ai.simple_visit(url)
                
                # 检查是否有版本过低的提示
                page_content = await ai.page.content()
                
                version_warnings = [
                    "版本过低", "version too old", "upgrade your browser",
                    "浏览器版本", "browser version", "不支持", "not supported",
                    "请升级", "please update"
                ]
                
                found_warning = False
                for warning in version_warnings:
                    if warning.lower() in page_content.lower():
                        print(f"⚠️  发现版本警告: {warning}")
                        found_warning = True
                        break
                
                if not found_warning:
                    print("✅ 未发现版本警告，兼容性良好")
                
                # 等待用户观察
                input(f"👀 请观察 {description} 页面是否正常显示。按Enter继续...")
                
            except Exception as e:
                print(f"❌ 访问失败: {e}")
        
        # 测试JavaScript功能
        print("\n🔧 测试JavaScript功能...")
        js_features = await ai.page.evaluate("""
            () => {
                return {
                    hasES6: typeof Promise !== 'undefined',
                    hasAsyncAwait: typeof(async function(){}) === 'function',
                    hasWebGL: !!window.WebGLRenderingContext,
                    hasCanvas: !!document.createElement('canvas').getContext,
                    hasLocalStorage: typeof Storage !== 'undefined',
                    chromeVersion: navigator.userAgent.match(/Chrome\\/([0-9]+)/)?.[1] || 'unknown'
                }
            }
        """)
        
        print("JavaScript功能测试结果:")
        for feature, status in js_features.items():
            print(f"  {feature}: {'✅' if status else '❌'} {status}")
        
    except Exception as e:
        print(f"❌ 测试过程中出错: {e}")
    
    finally:
        await ai.close_browser()
        print("\n🔒 浏览器已关闭")

if __name__ == "__main__":
    asyncio.run(test_browser_version())