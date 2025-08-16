from playwright.sync_api import sync_playwright
from playwright_stealth import stealth as stealth_sync
import time 

with sync_playwright() as p:
    browser = p.firefox.launch(headless=False)
    browser_context = browser.new_context()
    new = browser_context.new_page()
    time.sleep(5)
    pagina = new.goto("https://motos.coches.net/segunda-mano/?MinLitres=600&PowerHpFrom=55&PowerHpTo=70&MaxKms=20000&MaxPrice=6000&arrProvince=28&MakeIds%5B0%5D=75&MinYear=2022")
    time.sleep(4)
    print()
    input()

