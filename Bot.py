from randletter import RandLetter
from patchright.sync_api import sync_playwright

BotAmmount = int(input("How Many Bots?"))
GameID = input("What Is The Game ID?")
Blooket = "https://play.blooket.com/play"
bot_life = int(input("How Many Seconds Should The Bots Live For"))

with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome", headless=False)
    context = browser.new_context()
    page = context.new_page()

    page.goto(Blooket)
    game_input = page.locator('input[name="join-code"]')
    game_input.fill(GameID)
    page.click('button[type="submit"]')
    page.wait_for_timeout(5000)
    game_input = page.locator('input[name="gamer"]')
    game_input.fill(RandLetter(8))
    page.click('button[type="submit"]')
    page.wait_for_timeout(bot_life * 1000)