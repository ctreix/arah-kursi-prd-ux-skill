"""Uji kriteria penerimaan (ACCEPTANCE-CRITERIA.md) dengan Playwright.
Pemakaian: python3 tests/acceptance.py <path index.html> [nama]"""
import sys, re, json
from playwright.sync_api import sync_playwright
path = sys.argv[1]; name = sys.argv[2] if len(sys.argv) > 2 else path
URL = "file://" + __import__("os").path.abspath(path)
res = {}
def rec(k, ok, note=""): res[k] = (bool(ok), note)

def to_seats(pg, train=0):
    pg.goto(URL); pg.click("#go1"); pg.locator(".train").nth(train).click()

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 390, "height": 800})
    to_seats(pg)
    labs = pg.eval_on_selector_all(".seat", "e=>e.map(x=>x.getAttribute('aria-label')||'')")
    rec("AC-01", len(labs) == 40 and all(re.search(r"Kursi \d+[A-D], (tersedia|sudah terisi), (Searah|Berlawanan)", l) for l in labs), f"{len(labs)} kursi")
    body = pg.inner_text("body").upper()
    rec("AC-02", "DEPAN" in body and "BELAKANG" in body)
    chips = pg.eval_on_selector_all(".chip", "e=>e.map(x=>x.innerText)")
    rec("AC-03", sum(bool(re.search(r"\d", c)) for c in chips) >= 2, str(chips))
    # AC-04: empty state reachable via UI
    reach = False
    for t in range(3):
        to_seats(pg, t)
        for f in ("fwd", "bwd"):
            pg.click(f'.chip[data-f="{f}"]')
            if pg.locator(".empty").count() and pg.locator(".empty button").count(): reach = True
    rec("AC-04", reach)
    to_seats(pg)
    boxes = pg.eval_on_selector_all(".seat,.chip,.btn,.back,.train", "e=>e.filter(x=>x.offsetParent!==null).map(x=>{const r=x.getBoundingClientRect();return [x.className,Math.round(r.width),Math.round(r.height)]})")
    small = [x for x in boxes if x[1] < 44 or x[2] < 44]
    rec("AC-05", not small, f"{len(small)} elemen <44px" + (f", contoh {small[0]}" if small else ""))
    # AC-06 keyboard focus stays on seat
    pg.focus('.seat[data-id="2A"]'); pg.keyboard.press("Enter")
    rec("AC-06", pg.evaluate("document.activeElement&&document.activeElement.dataset&&document.activeElement.dataset.id")=="2A")
    # AC-07 steps labelled
    st = pg.inner_text("#steps")
    rec("AC-07", bool(re.search(r"[A-Za-z]{4,}", st)), repr(st[:30]))
    # AC-09 taken seat error + continue disabled
    pg.click('.seat[data-id="1A"]')
    rec("AC-09", pg.locator('[role=alert]').count() > 0 and pg.locator("#go3").is_disabled())
    # AC-11 Lanjut visible without scrolling after selecting seat
    pg.evaluate("window.scrollTo(0,0)"); pg.click('.seat[data-id="2A"]'); pg.evaluate("window.scrollTo(0,0)")
    bb = pg.locator("#go3").bounding_box()
    rec("AC-11", bb and bb["y"] + bb["height"] <= 800, f"bawah tombol y={round(bb['y']+bb['height']) if bb else None}")
    pg.click("#go3")
    rec("AC-12", "Searah" in pg.inner_text("#main") or "Berlawanan" in pg.inner_text("#main"))
    pg.click("#ch4")
    rec("AC-10", pg.locator(".seat.sel").count() == 1 and pg.locator(".seat.sel").get_attribute("data-id") == "2A")
    pg2 = b.new_page(viewport={"width": 360, "height": 740}); to_seats(pg2)
    pg2.click('.seat[data-id="2A"]')
    ov = pg2.evaluate("document.documentElement.scrollWidth-document.documentElement.clientWidth")
    rec("AC-08", ov <= 0, f"overflow {ov}px")
    b.close()
print(f"== {name}")
for k in sorted(res): print(f"{k}: {'LULUS' if res[k][0] else 'GAGAL'}  {res[k][1]}")
print("Total lulus:", sum(v[0] for v in res.values()), "dari", len(res))
json.dump({k:{"lulus":v[0],"catatan":v[1]} for k,v in res.items()}, open(f"/home/claude/arah-kursi-prd-ux-skill/tests/hasil-{re.sub(r'[^a-z0-9]+','-',name.lower())}.json","w"), ensure_ascii=False, indent=1)
