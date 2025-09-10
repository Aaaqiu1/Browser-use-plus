#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试视觉交互模式的浏览器选择功能
"""

import asyncio
from deepseek_browser_vision import interactive_vision_mode

async def test_vision_interaction():
    """测试视觉交互模式"""
    print("🧪 测试视觉交互模式的浏览器选择功能")
    print("=" * 50)
    print("1. 启动程序")
    print("2. 输入 'visit https://www.baidu.com'")
    print("3. 观察是否正确询问浏览器类型")
    print("4. 选择浏览器类型后继续测试")
    print("=" * 50)
    
    await interactive_vision_mode()

if __name__ == "__main__":
    asyncio.run(test_vision_interaction())