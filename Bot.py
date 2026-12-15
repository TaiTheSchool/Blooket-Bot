from randletter import RandLetter
from playwright.sync_api import sync_playwright

Name = RandLetter(8)
BotAmmount = int(input("How Many Bots?"))
GameID = int(input("What Is The Game ID?"))
Blooket = "https://play.blooket.com/play"

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()

    page.goto(Blooket)
    page.fill('input[name="Game ID"]', GameID)