import asyncio
import os
import random
from playwright.async_api import async_playwright

async def ensure_login():
    """
    检查并确保用户已登录。采用强力隐身方案抹除所有 Playwright 特征，防止跳转 about:blank。
    """
    profile_path = os.path.abspath("./data/mcp-chrome-profile")
    
    # 自动清理锁文件防止闪退
    lock_file = os.path.join(profile_path, "SingletonLock")
    if os.path.exists(lock_file):
        try: os.remove(lock_file)
        except: pass

    os.makedirs(profile_path, exist_ok=True)
    
    # macOS 正式版 Chrome 路径
    user_chrome_path = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    
    async with async_playwright() as p:
        executable = user_chrome_path if os.path.exists(user_chrome_path) else None
        
        context = await p.chromium.launch_persistent_context(
            profile_path,
            executable_path=executable,
            headless=False,
            no_viewport=True,
            user_agent="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            # 关键参数：禁用一系列可能暴露身份的开关
            args=[
                "--no-sandbox",
                "--disable-blink-features=AutomationControlled",
                "--disable-infobars",
                "--start-maximized",
                "--disable-extensions",
            ]
        )
        
        page = await context.new_page()

        # 【核心修改：全方位指纹抹除】注入一段更强大的脚本
        await page.add_init_script("""
            # 1. 抹除 webdriver 标识
            Object.defineProperty(navigator, 'webdriver', { get: () => undefined });
            
            # 2. 模拟真实 Chrome 的插件列表
            Object.defineProperty(navigator, 'plugins', { get: () => [1, 2, 3, 4, 5] });
            
            # 3. 模拟语言和硬件特征
            Object.defineProperty(navigator, 'languages', { get: () => ['zh-CN', 'zh'] });
            Object.defineProperty(navigator, 'hardwareConcurrency', { get: () => 8 });
            
            # 4. 修复 chrome 运行时对象
            window.chrome = { runtime: {}, loadTimes: function() {}, csi: function() {}, app: {} };
            
            # 5. 抹除自动化特有的权限请求特征
            const originalQuery = window.navigator.permissions.query;
            window.navigator.permissions.query = (parameters) => (
                parameters.name === 'notifications' ?
                Promise.resolve({ state: Notification.permission }) :
                originalQuery(parameters)
            );
        """)

        # 【策略修改：分两步访问】先去首页，再点进去，或者等一两秒再跳转
        print("正在启动隐身浏览器...")
        await page.goto("https://www.zhipin.com/", wait_until="domcontentloaded")
        await asyncio.sleep(random.uniform(1, 2)) # 随机等待，像真人
        
        print("正在尝试进入职位列表...")
        await page.goto("https://www.zhipin.com/web/geek/jobs", wait_until="networkidle")
        
        # 检查是否因为检测而跳转了
        if "about:blank" in page.url:
            print("\n检测到安全拦截！请执行以下操作：")
            print("1. 在当前浏览器的地址栏手动输入：https://www.zhipin.com/web/geek/jobs")
            print("2. 回车并完成登录/验证码。")
        
        try:
            # 等待登录成功的标志
            await page.wait_for_selector(".job-list-box", timeout=5000)
            print("已检测到登录状态。")
        except:
            print("\n" + "!"*40)
            print("请在浏览器中完成登录。完成后，API 将自动启动。")
            print("!"*40 + "\n")
            
            try:
                # 给用户十分钟时间登录
                await page.wait_for_selector(".job-list-box", timeout=600000)
                print("登录成功！正在保存环境并准备启动服务...")
            except Exception as e:
                print(f"等待登录超时: {e}")
        
        await context.close()

if __name__ == "__main__":
    asyncio.run(ensure_login())