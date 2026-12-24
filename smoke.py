from pathlib import Path
from tempfile import TemporaryDirectory
import io, json
from PIL import Image
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()
def png(image):
    buf=io.BytesIO()
    image.save(buf, "PNG")
    return {"name":"test.png","mimeType":"image/png","buffer":buf.getvalue()}

with sync_playwright() as p, TemporaryDirectory() as tmp:
    browser=p.chromium.launch(channel="chrome",headless=True)
    page=browser.new_page(viewport={"width":1240,"height":980},locale="en-US")
    page.set_default_timeout(4000)
    errors=[]
    page.on("pageerror",lambda e:errors.append(str(e)))
    page.goto((root/"index.html").as_uri())
    page.locator("#strip button").nth(3).click()
    assert page.evaluate("points")==[[32,26],[34,24],[35,21],[34,19],[32,20],[30,23],[29,27],[30,29]]
    def download(name):
        with page.expect_download() as info:
            page.locator("#"+name).click()
        target=Path(tmp)/name
        info.value.save_as(target)
        return target
    im=Image.open(download("save")).copy()
    data=json.loads(download("json").read_text())
    w,h=data["cell"]
    assert im.size==(w*8,h*3)
    assert len({im.crop((x*w,y*h,(x+1)*w,(y+1)*h)).tobytes() for x in range(8) for y in range(3)})==24
    sample=Image.open(download("sample"))
    sheet=Image.new("RGBA",(192,96))
    for i in range(2):
        sheet.paste(sample.crop((i*192,0,(i+1)*192,48)),(0,i*48))
    page.fill("#cols","4")
    page.fill("#rows","2")
    page.set_input_files("#file",png(sheet))
    page.wait_for_function("loaded && rows===2")
    page.evaluate("adjust(32,26)")
    page.click("#track")
    assert page.evaluate("points")==data["hand"]
    page.locator("#strip button").nth(3).click()
    page.keyboard.press("ArrowLeft")
    page.locator("#strip button").nth(0).click()
    page.click("#track")
    assert page.evaluate("points[3]")==[33,19]
    page.set_input_files("#weapon",png(Image.new("RGBA",(8,8),"red")))
    page.wait_for_function("rack.length===4")
    page.click("#grip",position={"x":2,"y":2})
    m=json.loads(download("json").read_text())
    assert m["items"][3]["grip"]==[0,0]
    sheet2=Image.open(download("save"))
    assert sheet2.size==(m["cell"][0]*4,m["cell"][1]*8)
    assert sheet2.getpixel((m["sourceOffset"][0]+32,m["sourceOffset"][1]+26+6*m["cell"][1]))[:3]==(255,0,0)
    page.click("#lang")
    page.set_viewport_size({"width":390,"height":844})
    assert page.evaluate("document.documentElement.scrollWidth<=390")
    assert not errors,errors
    browser.close()
    print("PASS 8 frame tracking, 24 cells, 4x2 reimport, frame locking, PNG gear grip, atlas, JSON and mobile layout")
