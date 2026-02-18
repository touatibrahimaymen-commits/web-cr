import urllib.robotparser as robotparser

robots_url = "https://iotwebplanet.com/robots.txt"
target_url = "https://iotwebplanet.com"

rp = robotparser.RobotFileParser()
rp.set_url(robots_url)
rp.read()

if rp.can_fetch("*", target_url):
    print("Scraping is allowed")
else:
    print("Scraping is NOT allowed")
