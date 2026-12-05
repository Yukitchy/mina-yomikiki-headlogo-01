# 本番 ~/oto-cockpit/kokai/index.html からヘッダーCSSとサムネを写して5案ボードを作る
import re,json,pathlib
src=pathlib.Path.home()/'oto-cockpit/kokai/index.html'
s=src.read_text()
L=s.splitlines()
css='\n'.join(L[6:19])  # :root〜.nav .all（本番7〜19行）
art=json.loads(re.search(r'const ART=(\{.*?\});',s).group(1))
THUMB=40
CASES=[(1,1.00),(2,1.10),(3,1.20),(4,1.35),(5,1.50)]
badges={'tourguide':3,'minradi':1,'akibanow':2,'shirouto-ai':1}
def tabs():
    out=[]
    for i,(k,v) in enumerate(art.items()):
        n=badges.get(k,0)
        out.append(f'<button class="tab{" on" if i==0 else ""}{"" if n else " zero"}"><img src="{v}" alt=""><span class="tab-b">{n}</span></button>' if n else f'<button class="tab{" on" if i==0 else ""} zero"><img src="{v}" alt=""></button>')
    return ''.join(out)
T=tabs()
def head(px): return f'<header class="nav"><div class="logo"><img src="logo.png" width="{px}" height="{px}" alt="よみきき"></div><nav class="shows">{T}</nav><span class="all">公開待ち 7本</span></header>'
rows=''
for no,r in CASES:
    px=round(THUMB*r)
    rows+=f'''<section class="case" id="c{no}"><div class="lab"><b>案{no}</b><span>サムネ比 {int(r*100)}%</span><em>ロゴ {px}px ／ サムネ {THUMB}px（選択中 {round(THUMB*1.1)}px）</em></div>
<div class="pc">{head(px)}</div><div class="sp"><div class="phone">{head(px)}</div><small>スマホ幅 390px</small></div></section>'''
html=f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>よみきき ヘッダーロゴのサイズ 5案</title><link rel="icon" href="logo.png">
<style>{css}
button{{border:0;background:none;cursor:pointer;font:inherit}}
.logo img{{display:block}}
/* 本番 @media(max-width:760px) をスマホ枠に当てる */
.phone .nav{{padding:0 14px;gap:12px}}.phone .nav .all{{display:none}}
.nav{{position:static}}
.top{{max-width:1240px;margin:0 auto;padding:40px 32px 8px}}
.top h1{{font:800 26px/1.4 "Noto Sans JP";color:var(--ink);margin:0 0 8px}}.top p{{margin:0;color:var(--gr);font-size:14px}}
.case{{max-width:1240px;margin:0 auto;padding:28px 32px;border-top:2px solid var(--ink)}}
.case+.case{{margin-top:12px}}
.lab{{display:flex;flex-wrap:wrap;align-items:baseline;gap:14px;margin-bottom:14px}}.lab b{{font:800 22px "Inter Tight","Noto Sans JP";color:var(--ink)}}
.lab span{{font:700 16px "Inter Tight";color:var(--g)}}.lab em{{font-style:normal;font-size:13px;color:var(--gr)}}
.pc{{background:var(--bg);border:1px solid var(--sm);overflow:hidden}}
.sp{{margin-top:16px;display:flex;align-items:flex-end;gap:12px}}.phone{{width:390px;border:1px solid var(--sm);overflow:hidden;background:var(--bg)}}
.sp small{{font-size:13px;color:var(--gr)}}
@media(max-width:760px){{.top,.case{{padding-left:14px;padding-right:14px}}.pc{{display:none}}.phone{{width:100%;max-width:390px}}.sp{{flex-direction:column;align-items:flex-start}}}}
</style></head><body>
<div class="top"><h1>よみきき ヘッダーロゴのサイズ 5案</h1><p>番組タブのサムネ（40px）を基準にロゴの大きさだけを変えています。ロゴ画像の透明な余白は切り落としてあるので、表示サイズ＝見た目の大きさです。ヘッダーの高さ64px・CSS・サムネは本番のまま。上がPC幅、下がスマホ幅です。</p></div>
{rows}
<div class="top"><p>番号で選んでください。選んだ案を本番へ反映します。</p></div>
</body></html>'''
pathlib.Path(__file__).resolve().parent.parent.joinpath('index.html').write_text(html)
print('ok',len(html))
