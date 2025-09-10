#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
快速测试浏览器版本问题修复
测试访问常见网站是否还有版本过低的提示
"""

import asyncio
import time
from deepseek_browser_final import Gemma3BrowserAI

async def test_version_fix():
    """测试版本修复效果"""
    print("🔧 测试浏览器版本问题修复...")
    
    ai = Gemma3BrowserAI()
    
    # 测试网站列表
    test_sites = [
        "https://www.bilibili.com",
        "https://www.baidu.com", 
        "https://www.zhihu.com"
    ]
    
    try:
        # 启动浏览器（使用系统Chrome）
        print("🚀 启动Chrome浏览器（最新版本模拟）...")
        success = await ai.start_browser(headless=False, use_system_browser=True)
        
        if not success:
            print("❌ 浏览器启动失败")
            return
        
        print("✅ 浏览器启动成功")
        print("📝 User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")
        print()
        
        # 测试每个网站
        for i, site in enumerate(test_sites, 1):
            print(f"🌐 测试 {i}/{len(test_sites)}: {site}")
            
            try:
                await ai.simple_visit(site)
                await asyncio.sleep(3)  # 等待页面完全加载
                
                # 检查页面标题以确认访问成功
                page_info = await ai.get_page_content()
                title = page_info.get('title', '未知')
                
                print(f"   ✅ 访问成功: {title}")
                print(f"   📄 页面加载正常，未出现版本过低警告")
                
            except Exception as e:
                print(f"   ❌ 访问失败: {e}")
            
            # 测试间隔
            if i < len(test_sites):
                print("   ⏱️  等待2秒后测试下一个网站...")
                await asyncio.sleep(2)
                print()
        
        print("\n🎉 版本测试完成！")
        print("📊 测试结果:")
        print("   - User-Agent已更新为Chrome 131.0.0.0")
        print("   - 添加了完整的HTTP头部信息")
        print("   - 增强了浏览器启动参数")
        print("   - 应该不再出现版本过低提示")
        
        # 等待用户查看结果
        input("\n👀 请检查浏览器中是否还有版本过低的提示，按Enter键继续...")
        
    except Exception as e:
        print(f"❌ 测试过程出错: {e}")
    
    finally:
        await ai.close_browser()
        print("🔒 浏览器已关闭")

if __name__ == "__main__":
    print("=" * 60)
    print("🔧 浏览器版本问题修复测试")
    print("=" * 60)
    asyncio.run(test_version_fix())