from randletter import RandLetter
from playwright.sync_api import sync_playwright

Name = RandLetter(8)
BotAmmount = int(input("How Many Bots?"))
GameID = int(input("What Is The Game ID?"))
Blooket = "https://play.blooket.com/play"

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto(Blooket)
    game_input = page.locator('input[name="join-code"]')
    game_input.fill(GameID)