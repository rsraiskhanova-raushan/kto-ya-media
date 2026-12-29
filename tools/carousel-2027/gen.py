# Шаблон каруселей Academia369 (сине-бежевый), 1080x1350.
# Запуск: python3 gen.py content/2027-01-05.json <папка_вывода>
import json, sys, html, subprocess, tempfile
from pathlib import Path
from PIL import Image
HERE = Path(__file__).resolve().parent
slides = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")); out = Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
CSS = f"""@font-face{{font-family:M;src:url(file://{HERE}/fonts/Manrope.ttf);font-weight:200 800}}
*{{box-sizing:border-box;margin:0}}html,body{{width:1080px;height:1350px;overflow:hidden}}
body{{font-family:M;font-size:42px;line-height:58px;color:#1F2A33;background:#F4F3EF;position:relative}}
.dark{{background:#35586B;color:#fff}} .in{{position:absolute;left:100px;right:100px;top:100px}}
.kick{{font-size:26px;line-height:36px;font-weight:600;color:#35586B;text-transform:uppercase;margin-bottom:22px}}
h2{{font-size:72px;line-height:80px;font-weight:700;color:#35586B}} .dark h2{{color:#fff;font-size:68px}}
.lab{{font-size:26px;line-height:36px;font-weight:600;color:#54636D;margin:54px 0 16px}}
p+p{{margin-top:32px}} .free{{margin-top:44px}} .rule{{position:absolute;left:100px;top:100px;width:120px;height:6px;background:#fff}}
.cover{{position:absolute;left:100px;right:80px;top:305px}} h1{{font-size:92px;line-height:100px;font-weight:700}} .sub{{margin-top:42px}}
.box{{background:#fff;border-radius:18px;padding:40px;color:#1F2A33;font-weight:700;line-height:56px}} .bot{{position:absolute;left:100px;right:100px;bottom:140px}}
.box small{{display:block;font-size:26px;line-height:36px;font-weight:600;color:#A34E2B;margin-bottom:12px}} .cta{{margin-top:56px}}
.name{{position:absolute;left:100px;bottom:140px;font-size:30px;line-height:40px}} .pg{{position:absolute;right:100px;bottom:60px;font-size:28px;line-height:44px;color:#54636D}} .dark .pg{{color:#fff}}"""
e = lambda t: html.escape(t).replace("\n", "<br>")
def page(s, i):
    dark = s["type"] in ("cover", "cta"); ps = "".join(f"<p>{e(p)}</p>" for p in s.get("body", []))
    if s["type"] == "cover": b = f'<div class="rule"></div><div class="cover"><h1>{e(s["title"])}</h1><div class="sub">{e(s["sub"])}</div></div>'
    elif s["type"] == "cta": b = f'<div class="in"><h2>{e(s["title"])}</h2><div class="free">{ps}</div><div class="box cta">{e(s["box"])}</div></div>'
    else:
        k = f'<div class="kick">{e(s["kick"])}</div>' if s.get("kick") else ""
        l = f'<div class="lab">{e(s["label"])}</div>' if s.get("label") else '<div class="free"></div>'
        bl = f'<small>{e(s["box_label"])}</small>' if s.get("box_label") else ""
        b = f'<div class="in">{k}<h2>{e(s["title"])}</h2>{l}{ps}</div><div class="box bot">{bl}{e(s["box"])}</div>'
    n = '<div class="name">Райсханова Раушан</div>' if dark else ""
    return f'<!doctype html><meta charset=utf-8><style>{CSS}</style><body class="{"dark" if dark else ""}">{b}{n}<div class="pg">{i}</div>'
with tempfile.TemporaryDirectory() as t:
    for i, s in enumerate(slides, 1):
        h, p = Path(t, "s.html"), Path(t, "s.png"); h.write_text(page(s, i), encoding="utf-8"); p.unlink(missing_ok=True)
        subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files", "--window-size=1080,1500", f"--screenshot={p}", f"file://{h}"], check=True, capture_output=True, timeout=90)
        Image.open(p).convert("RGB").crop((0, 0, 1080, 1350)).save(out / f"{i:02d}.jpg", quality=93)
