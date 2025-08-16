import time
import random
from playwright.sync_api import sync_playwright
from playwright_stealth import Stealth

def human_scroll(page, scrolls=5):
    """Simula desplazamiento humano en la página."""
    for _ in range(scrolls):
        page.mouse.wheel(0, random.randint(300, 800))
        time.sleep(random.uniform(1.0, 2.5))

with sync_playwright() as p:
    # Abrir Firefox visible
    browser = p.firefox.launch(headless=False)

    # Crear contexto con datos "humanos"
    context = browser.new_context(
        user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                   "AppleWebKit/537.36 (KHTML, like Gecko) "
                   "Chrome/127.0.0.1 Safari/537.36",
        viewport={"width": 1366, "height": 768}
    )

    page = context.new_page()

    # Ocultar huellas de bot
   
    # Ir a la página
    page.goto("https://motos.coches.net/segunda-mano/madrid/", timeout=60000)

    # Simular comportamiento humano
    time.sleep(random.uniform(2.0, 4.0))
    human_scroll(page, scrolls=8)

    # Mantener el navegador abierto para inspección manual
    input("Pulsa ENTER para cerrar el navegador...")

    browser.close()
