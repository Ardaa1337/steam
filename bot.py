import discord
import asyncio
from playwright.async_api import async_playwright

TOKEN = "MTQ2MjUxODM3NTI1MDEzMzA3NA.GzfmJa.tWvMPohf0O1FlxHl-kw5IAy0UnfBmmu3kubB7Q"
CHANNEL_ID = 1413599276818497738

STEAMDB_URL = "https://steamdb.info/calculator/76561199883458792/"
SCREENSHOT_PATH = "steamdb.png"

intents = discord.Intents.default()
client = discord.Client(intents=intents)


async def take_screenshot():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page(viewport={"width": 1920, "height": 1080})

        await page.goto(STEAMDB_URL)
        await page.wait_for_timeout(6000)

        await page.screenshot(path=SCREENSHOT_PATH, full_page=True)
        await browser.close()


async def loop_task():
    await client.wait_until_ready()
    channel = client.get_channel(CHANNEL_ID)

    while True:
        try:
            await take_screenshot()

            await channel.send(
                content="🎮 SteamDB Oyun Saatleri",
                file=discord.File(SCREENSHOT_PATH)
            )

            print("Gönderildi")

        except Exception as e:
            print("Hata:", e)

        await asyncio.sleep(7200)


@client.event
async def on_ready():
    print("Bot aktif:", client.user)
    client.loop.create_task(loop_task())


client.run(TOKEN)
