import asyncio
import os
import urllib.parse
import random
import logging
from playwright.async_api import async_playwright

logger = logging.getLogger(__name__)

# 模拟真人随机延迟
async def human_delay():
    await asyncio.sleep(random.uniform(2, 4))

async def search_boss_zhipin(keyword: str) -> str:
    """
    通过 CDP 连接接管已有的 Chrome 浏览器。
    不再启动新进程，而是直接操作你手动登录好的窗口。
    """
    async with async_playwright() as p:
        try:
            # 连接到手动启动的 Chrome 调试端口
            browser = await p.chromium.connect_over_cdp("http://localhost:9222")
            context = browser.contexts[0]
            # 获取当前活动的页面，不新建标签页以减少特征
            page = context.pages[0] if context.pages else await context.new_page()
            
            # 策略：模拟真人从首页搜索
            logger.info("正在通过已有浏览器访问首页...")
            await page.goto("https://www.zhipin.com/", wait_until="domcontentloaded")
            await human_delay()
            
            # 定位搜索框并模拟打字
            search_input = await page.wait_for_selector(".ipt-search")
            await search_input.click()
            await asyncio.sleep(random.uniform(0.5, 1.0))
            
            logger.info(f"模拟打字搜索: {keyword}")
            for char in keyword:
                await page.keyboard.press(char)
                await asyncio.sleep(random.uniform(0.1, 0.3))
            
            await page.keyboard.press("Enter")
            
            # 等待结果并模拟滚动
            await page.wait_for_selector(".job-list-box", timeout=15000)
            await page.mouse.wheel(0, 500)
            await human_delay()
            
            return await page.content()
            
        except Exception as e:
            return f"CDP 连接失败: {str(e)}。请确保 Chrome 已带参数启动且 9222 端口可用。"

async def search_jobs(url: str) -> str:
    """通用 CDP 抓取逻辑"""
    async with async_playwright() as p:
        try:
            browser = await p.chromium.connect_over_cdp("http://localhost:9222")
            page = browser.contexts[0].pages[0]
            await page.goto(url, wait_until="networkidle")
            return await page.content()
        except Exception as e:
            return f"抓取失败: {str(e)}"