"""Play the Roswell game on a phone-sized viewport and save screenshots."""
import subprocess, time, json
from playwright.sync_api import sync_playwright

srv = subprocess.Popen(
    ["python3", "-m", "http.server", "8766"],
    cwd="..", stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
)
time.sleep(0.8)
S = json.load(open("stories/roswell.json"))
errs = []
console = []
with sync_playwright() as p:
    b = p.chromium.launch(
        executable_path="/usr/bin/google-chrome-stable",
        args=["--no-sandbox", "--disable-dev-shm-usage"],
    )
    pg = b.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=2)
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.on("console", lambda m: console.append(m.type + ": " + m.text) if m.type == "error" else None)
    pg.context.on("response", lambda r: console.append(f"http {r.status} {r.url}") if r.status >= 400 else None)
    pg.goto("http://127.0.0.1:8766/roswell/index.html", wait_until="networkidle")
    pg.wait_for_selector("#go")
    text = pg.inner_text("body")
    assert "Cloth on Vickery Creek" in text
    assert "Cherokee Tribune" not in text
    assert "LivingInWoodstock" not in text and "livinginwoodstock" not in text.lower()
    assert "G-L8272G98X7" not in pg.content()
    assert "770" not in text
    href = pg.get_attribute("footer.sponsor a", "href")
    assert href == "https://homesalesforce.com"
    assert "Sponsored by HomeSalesForce.com" in text
    pg.screenshot(path="/opt/cursor/artifacts/roswell-start.png", full_page=True)
    pg.click("#go")
    pg.wait_for_selector("button[data-i]")
    # one full path: square -> primrose -> church -> bulloch -> mill -> north
    for i in (1, 0, 0, 0, 0):
        pg.click(f'button[data-i="{i}"]')
        pg.wait_for_selector("h2")
    assert pg.locator("#again").count() == 1
    assert "What really happened" in pg.inner_text("body")
    pg.click("#map")
    pg.wait_for_selector(".route")
    assert pg.locator(".route li").count() == len(S["route"])
    pg.click('a.open[data-s="6"]')
    pg.wait_for_selector(".quiz")
    assert pg.locator(".photo img").count() == 1
    pg.click('button[data-q="0"]')
    assert pg.inner_text("#qr") == "Correct!"
    pg.screenshot(path="/opt/cursor/artifacts/roswell-stop.png", full_page=True)
    # wrong answer on another stop, then play its chapter
    pg.click("#tl")
    pg.click('a.open[data-s="11"]')
    pg.wait_for_selector(".photo")
    pg.click('button[data-q="1"]')
    assert "Not quite" in pg.inner_text("#qr")
    pg.click("#play")
    pg.click('button[data-i="0"]')
    pg.click('button[data-i="0"]')
    pg.wait_for_selector("#replay")
    assert "Walk on to stop 12" in pg.inner_text("#walk")
    # walk every stop's quiz once
    pg.goto("http://127.0.0.1:8766/roswell/index.html")
    pg.click("#map")
    pg.click("#tourgo")
    for k, r in enumerate(S["route"]):
        pg.wait_for_selector(".quiz")
        assert f"Stop {r['stop']} of" in pg.inner_text(".top")
        pg.click(f'button[data-q="{r["quiz"]["answer"]}"]')
        assert pg.inner_text("#qr") == "Correct!"
        expect_photo = 1 if r.get("photo") else 0
        assert pg.locator(".photo").count() == expect_photo
        if k < len(S["route"]) - 1:
            pg.click("#next")
    b.close()
srv.kill()
bad = [c for c in console if "error" in c.lower() and "favicon" not in c.lower()]
print("pageerrors", errs)
print("console", bad)
assert not errs, errs
assert not bad, bad
print("ui ok", len(S["route"]), "stops")
