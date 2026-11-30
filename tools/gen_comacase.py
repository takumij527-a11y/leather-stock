"""148 コマンダンテ C40 の筒型レザーケース（tkgcraft35「コマンダンテレザーケース」の写真を見て再現）。
ミル本体（Ø61・全高160）をジャーごと差し込む底付きの筒。外したハンドルは横のベルトで留め、上に三つ編みの持ち手。
tools/ で実行 → ../pat/148.svg と ../data_comacase.json
"""
import json, os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from svgx import T
from svglib import rr

ROOT = os.path.join(os.path.dirname(__file__), "..")
DATE = "2026-11-30"
t = 2.0
ID = 62                                   # 内径（本体Ø61＋すき間1）
C = round(math.pi * (ID + t))             # 革の中心で一周 ≒201
H = 145                                   # 筒の高さ（上の軸まわりを少し出す）
OV = 0                                    # 縦は重ねず突き合わせ（クロスステッチ）

s = T(330, 360)
s.cut(rr(0, 0, C + OV, H, 0))
for yy in range(6, int(H - 8), 6):
    s.hole(4, yy, 0.9); s.hole(C - 4, yy, 0.9)
s.text(10, 18, "両端：突き合わせて×のクロスステッチ（穴ピッチ6・端から4）", 0.42, "#8a7a6d", anchor="start")
for x in range(6, int(C - 3), 4):
    s.hole(x, H - 2, 0.7)
s.text((C + OV) / 2, H / 2, "①筒", 1.0, bold=True)
s.text((C + OV) / 2, H - 14, "下の縁：コマ合わせ縫い（底を内側にはめ、側面の下2mmから底のコバへ斜めに。ピッチ4）", 0.42, "#8a7a6d")
s.hole(C / 2 + OV, 95, 2.5); s.text(C / 2 + OV, 106, "⑤ベルトの付け根（背）", 0.42, "#8a7a6d")
s.dim(0, 0, C + OV, 0, f"{C}（重ねなし）", -10); s.dim(C + OV, 0, C + OV, H, f"{H}", -12)
# ② 底（2枚貼り）
cx, cy = 260, 40
s.cut(f"M{cx-ID/2},{cy} A{ID/2},{ID/2} 0 1 0 {cx+ID/2},{cy} A{ID/2},{ID/2} 0 1 0 {cx-ID/2},{cy} Z")
s.text(cx, cy, "②底", 0.8, bold=True); s.text(cx, cy + 12, f"Ø{ID}（2枚貼り＝厚み約4）", 0.42, "#8a7a6d")
s.dim(cx - ID / 2, cy + ID / 2 + 4, cx + ID / 2, cy + ID / 2 + 4, f"Ø{ID}", 8)
# ③ 持ち手のタブ（Dカン）
tx, ty = 0, 175
for i in range(2):
    x = tx + i * 34
    s.cut(rr(x, ty, 14, 44, 3)); s.fold(x, ty + 22, x + 14, ty + 22); s.hole(x + 7, ty + 8, 1.2); s.hole(x + 7, ty + 36, 1.2)
s.text(31, ty + 56, "③タブ 14×44（2）", 0.45, bold=True); s.text(31, ty + 66, "二つ折りでDカンを通し、筒の上の左右に縫う", 0.38, "#8a7a6d")
# ④ 三つ編みの持ち手
bx, by = 90, 175
s.cut(rr(bx, by, 24, 120, 3))
for k in (8, 16):
    s.el.append(f'<line x1="{bx+k}" y1="{by+12}" x2="{bx+k}" y2="{by+108}" stroke="#2b211b" stroke-width="{1*s.k:.2f}"/>')
s.hole(bx + 12, by + 5, 1.5); s.hole(bx + 12, by + 115, 1.5)
s.text(bx + 34, by + 30, "④持ち手 24×260", 0.5, bold=True, anchor="start")
s.text(bx + 34, by + 42, "（途中省略。両端12を残して", 0.4, "#8a7a6d", anchor="start")
s.text(bx + 34, by + 52, "幅8×3本に切り込み→三つ編み）", 0.4, "#8a7a6d", anchor="start")
s.text(bx + 34, by + 64, "両端をナスカンに巻いて縫う", 0.4, "#8a7a6d", anchor="start")
# ⑤ ハンドル押さえのベルト
L5 = C + 15 + 25
ex, ey = 0, 308
s.cut(f"M{ex},{ey} L{ex+L5-10},{ey} A10,10 0 0 1 {ex+L5-10},{ey+20} L{ex},{ey+20} Z")
s.hole(ex + 12, ey + 10, 2.5); s.hole(ex + L5 - 12, ey + 10, 2.5)
s.text(ex + L5 / 2, ey + 10, f"⑤ベルト {L5}×20（一周{C}＋アーム分15＋重ね25）", 0.45, bold=True)
s.text(ex + 12, ey + 30, "ギボシ（筒に）", 0.38, "#8a7a6d"); s.text(ex + L5 - 12, ey + 30, "穴＋切り込み", 0.38, "#8a7a6d")
s.note(-26, 372, [f"内径{ID}は C40 本体Ø61＋1。作る前に本体の周りを測り、{C}を「測った周＋革厚2×3.14」に合わせる",
                  "①は端を突き合わせて×のクロスステッチで筒に。②をはめてコマ合わせ縫い（底は2枚貼りで厚み4以上、縫い線は下2mm）",
                  "⑤は筒の背の1点で留め、外したハンドルのアームの上から巻いてギボシ",
                  "持ち手は③のDカンにナスカンで付け外し。純正ハンドル・社外ハンドルとも、アームが⑤の下に入る"], 0.55)
s.save(os.path.join(ROOT, "pat", "148.svg"), f"C40 筒型レザーケース 内径Ø{ID}×高さ{H}／底付き・三つ編み持ち手・ハンドル押さえ")

G = ["https://baseec-img-mng.akamaized.net/images/item/origin/1d159f743ec0834fc0c6c28ed0b3d705.jpg",
     "https://baseec-img-mng.akamaized.net/images/item/origin/cb8a0d487d12e8105de48a84498b328e.jpg",
     "https://baseec-img-mng.akamaized.net/images/item/origin/3425ec2cdac6012947dc2b1e499335eb.jpg",
     "https://baseec-img-mng.akamaized.net/images/item/origin/0da5974a8a8482b9b2f41998b366ab18.jpg",
     "https://baseec-img-mng.akamaized.net/images/item/origin/38ed8df20a332c39ba441e20bb15c0dc.jpg"]
item = dict(no="148", date=DATE, type="財布・小物", name="コマンダンテ C40 の筒型レザーケース（三つ編み持ち手）",
    src="tkgcraft35「コマンダンテレザーケース」（BASE）を参考に再現（個人製作用・刻印は自分のもの）",
    url="https://tkgcraft35.base.shop/items/87334280", photos=G,
    structure="（写真で確認）ミルをジャーごと上から差し込む底付きの革の筒。縦の継ぎ目は端を突き合わせたクロスステッチ。上の軸まわりだけ少し出る。筒の外に横向きのベルトがあり、外したハンドルのアームをその下にはさんで留める。上の左右に真鍮の金具で三つ編みの革の持ち手を付ける。底は丸い革を内側にはめ、側面の下の縁からコマ合わせ縫いで一周縫う。",
    size=f"内径Ø{ID}×高さ{H}（外径約Ø66）", spec="イタリアンレザー（エルバマット等）2.0mm、底は2.0mm×2枚貼り、真鍮Dカン2・ナスカン2・ギボシ1",
    level="★★★", status="候補", fav=False, arch=False, tags=["コーヒー"],
    memo="元作品 16,000円（2026-11-30 時点 SOLD OUT）。純正ハンドル・ブラッククランク・社外ハンドルにも対応とのこと。",
    pattern="pat/148.svg",
    parts=[["①筒", f"{C}×{H}（重ねなし・突き合わせ）", "1", "2.0mm"], ["②底", f"Ø{ID}", "2（貼り合わせ）", "2.0mm"], ["③タブ", "14×44", "2", "1.5mm"],
           ["④三つ編みの持ち手", "24×260", "1", "1.5mm"], ["⑤ハンドル押さえのベルト", f"{L5}×20", "1", "2.0mm"], ["Dカン・ナスカン", "真鍮 小", "各2", "-"], ["ギボシ", "小", "1", "-"]],
    patnote=f"写真で立体確認済み（{DATE}）。①③を筒の上の左右に縫う ②①を丸め、両端を突き合わせて×のクロスステッチ（穴ピッチ6・端から4、本体にかぶせて濡らし、乾かして形を付ける）③②を2枚貼り（厚み4以上）、コバを平らに削って磨いてから内側にはめ、コマ合わせ縫い：側面の下2mmの線に菱目（ピッチ4）を打ち、菱錐を斜め下に向けて底のコバの中心へ通して縫う ④⑤を筒の背に1点留め（2目）、先にギボシと穴 ⑤④を三つ編みにして両端をナスカンに巻いて縫う。寸法は推定。",
    reviewed=DATE)
json.dump(item, open(os.path.join(ROOT, "data_comacase.json"), "w"), ensure_ascii=False, indent=1)
print(C, L5)
