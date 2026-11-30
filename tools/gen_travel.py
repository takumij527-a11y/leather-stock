"""147 コマンダンテ C40 トラベルバッグ（純正 Travel Bag #1 を参考に総革で再現・ファスナーなしのトランク型）。
純正：コットン＋イタリアンレザー、約220×240×70、3方ぐるりのYKKファスナーで本のように開く（販売店の表記）。
tools/ で実行 → ../pat/147.svg と ../data_travel.json
"""
import json, os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from svgx import T
from svglib import rr

ROOT = os.path.join(os.path.dirname(__file__), "..")
DATE = "2026-11-30"
W, H, D, R = 240, 220, 70, 20          # 仕上がり 横×縦×厚み、角R
half = D // 2                           # 片側のマチ 35
corner = math.pi * R / 2                # 角1つ分の弧の長さ ≒31.4
L3 = round(2 * (H - 2 * R) + (W - 2 * R) + 2 * corner)   # 3方マチ（左辺＋上＋右辺＋上の角2つ）≒623
Lb = round((W - 2 * R) + 2 * corner)                      # 底マチ（底＋下の角2つ）≒263

s = T(560, 600)
# ① 前後パネル
for i, x0 in enumerate((0, 260)):
    s.cut(rr(x0, 0, W, H, R))
    s.text(x0 + W / 2, 100, "①外パネル（前・後ろ）" if i == 0 else "①外パネル（同じ形）", 0.8, bold=True)
s.dim(0, H, W, H, f"{W}", 12); s.dim(W, 0, W, H, f"{H}", -12)
s.text(W / 2, 125, f"角R{R}", 0.5, "#8a7a6d")
# 取っ手の位置（前・後ろとも）
for x0 in (0, 260):
    for tx in (x0 + 70, x0 + 170):
        s.el.append(f'<rect x="{tx-17}" y="12" width="34" height="42" fill="none" stroke="#2b211b" stroke-width="{0.7*s.k:.2f}" stroke-dasharray="3 2"/>')
        s.sline(tx - 13, 16, tx + 13, 50); s.sline(tx + 13, 16, tx - 13, 50)
s.text(W / 2, 64, "取っ手のタブ位置（×縫い）", 0.42, "#8a7a6d")
s.el.append(f'<rect x="{260+150}" y="160" width="60" height="30" fill="none" stroke="#2b211b" stroke-width="{0.7*s.k:.2f}" stroke-dasharray="3 2"/>')
s.text(260 + 180, 200, "ロゴ札の位置（刻印は自分のもの）", 0.4, "#8a7a6d")

# ② 3方マチ（片側 2本）と底マチ
y = 262
s.cut(rr(0, y, 520, half, 0)); s.text(260, y + 15, f"②3方マチ（片側）{L3}×{half}　2本（長いので2〜3枚はぎも可）", 0.55, bold=True)
s.dim(0, y + half, 520, y + half, f"{L3}（途中省略）", 10); s.dim(520, y, 520, y + half, f"{half}", -12)
s.text(260, y + 72, "片側の長辺＝外パネルに縫う／反対の長辺＝合わせ口（縫わずにコバを磨く。前後の口がぴったり合う）。裏に床芯を貼って口を張らせる", 0.42, "#8a7a6d")
y2 = 345
s.cut(rr(0, y2, Lb, D, 0)); s.text(Lb / 2, y2 + D / 2, f"③底マチ {Lb}×{D}", 0.7, bold=True)
s.fold(0, y2 + D / 2, Lb, y2 + D / 2); s.text(Lb / 2, y2 + D / 2 + 12, "開くとここが背（ちょうつがい）になる", 0.42, "#8a7a6d")
s.dim(0, y2 + D, Lb, y2 + D, f"{Lb}", 10); s.dim(Lb, y2, Lb, y2 + D, f"{D}", -12)
# ④ 取っ手・タブ
hx = 302
s.cut(rr(hx, y2, 24, 160, 4)); s.text(hx + 12, y2 + 175, "④取っ手 24×320", 0.42, bold=True); s.text(hx + 12, y2 + 186, "（2本・半分省略）", 0.38, "#8a7a6d")
s.text(hx + 12, y2 + 100, "丸めて縫う", 0.4, "#8a7a6d")
s.cut(rr(hx + 40, y2, 34, 42, 4)); s.sline(hx + 44, y2 + 4, hx + 70, y2 + 38); s.sline(hx + 70, y2 + 4, hx + 44, y2 + 38)
s.text(hx + 57, y2 + 52, "⑤タブ 34×42（4）", 0.45)
# ⑥ 内装：ミルを留めるベルト、ジャーの筒、ポケット
ix = 390
s.cut(rr(ix, y2, 20, 150, 10)); s.hole(ix + 10, y2 + 10, 2.5); s.hole(ix + 10, y2 + 140, 2.5)
s.text(ix + 10, y2 + 165, "⑥ミル留め", 0.42, bold=True); s.text(ix + 10, y2 + 176, "20×150（2）", 0.38, "#8a7a6d")
s.cut(rr(ix + 40, y2, 70, 110, 0)); s.text(ix + 75, y2 + 50, "⑦ジャー入れ", 0.5, bold=True)
s.text(ix + 75, y2 + 64, "70×110（筒に縫う）", 0.4, "#8a7a6d")
s.cut(rr(ix + 40, y2 + 120, 130, 90, 0)); s.text(ix + 105, y2 + 160, "⑧ふたの内ポケット 180×130", 0.45, bold=True)
s.text(ix + 105, y2 + 174, "（図は縮小。上の口にスプーン・ブラシ差し）", 0.38, "#8a7a6d")

# ⑨ 留めベルト・⑩尾錠タブ（ファスナーの代わり）
by9 = 455
s.cut(f"M0,{by9} L220,{by9} A10,10 0 0 1 220,{by9+20} L0,{by9+20} Z")
for k in range(5): s.hole(150 + k * 15, by9 + 10, 1.5)
s.text(80, by9 + 10, "⑨留めベルト 230×20", 0.5, bold=True)
s.text(80, by9 + 30, "根元60を後ろパネル上の中央に縫う→上を越えて前へ。先に穴5つ（15間隔）", 0.38, "#8a7a6d")
s.cut(rr(0, by9 + 45, 60, 20, 3)); s.fold(30, by9 + 45, 30, by9 + 65); s.hole(30, by9 + 55, 2.0)
s.text(70, by9 + 55, "⑩尾錠タブ 60×20：尾錠20mmを通して二つ折り、前パネル上の中央に縫う", 0.38, "#8a7a6d", anchor="start")
s.note(-26, 575, ["開き方：前と後ろが厚み35のトレー2つになり、底の③が蝶番で本のように開く。閉じたら⑨ベルトを上から前へ回して⑩の尾錠で留める（ファスナーなし）",
                  "左側（後ろ）にミル（ハンドルを付けたまま横向き）を⑥2本のベルトで留め、横に⑦ジャー入れ。右側（前）の内側に⑧ポケット",
                  "保護したいなら外パネルと内貼りの間に3〜5mmのウレタン芯（純正は中わた入り）。寸法は販売店表記の約220×240×70から"], 0.55)
s.save(os.path.join(ROOT, "pat", "147.svg"), f"C40 トラベルバッグ（総革） 仕上がり{W}×{H}×{D}／ファスナーなしのトランク型・ベルト留め")

item = dict(
    no="147", date=DATE, type="バッグ", name="コマンダンテ C40 トラベルバッグ（総革・ファスナーなしのトランク型）",
    src="Comandante 純正「Travel Bag #1 Black」（コットン＋イタリアンレザー）を参考に、総革で再現（個人製作用・ロゴは入れない）",
    url="https://comandantegrinder.com/products/travel-bag-black",
    photos=["https://cdn.shopify.com/s/files/1/0875/2057/5818/files/Travel-Bag-Black-1-New.jpg?v=1744811658&width=800",
            "https://cdn.shopify.com/s/files/1/0875/2057/5818/files/Travel-Bag-Black-2_Web-Site.jpg?v=1744811658&width=800",
            "https://cdn.shopify.com/s/files/1/0875/2057/5818/files/Travel-Bag-Black-3-Web-Site.jpg?v=1744811658&width=800",
            "https://cdn.shopify.com/s/files/1/0875/2057/5818/files/Travel-Bag-Black-4-Web-Site.jpg?v=1744811658&width=800"],
    structure="（写真で確認）角の丸い箱形のバッグ。純正は3方ファスナーで本のように開くが、ここではファスナーをやめ、前後を浅いトレー2つにして底を蝶番に、上のベルト＋尾錠で閉じるトランク型にする。上に革の取っ手2本（付け根は×縫いのタブ）。中は左側にハンドルを付けたままのミルを2本の革ベルト（ホック）で留め、横に予備のジャー（豆袋）入れ、右側のふたの内側にスプーン・ブラシ用のポケット。純正は布＋中わた、ここでは総革で作る想定。",
    size=f"{W}×{H}×{D}（販売店の表記 約220×240×70）",
    spec="外：ヌメ革またはオイルレザー1.5mm、内装0.8〜1.0mm、（保護したいなら）ウレタン芯3〜5mm、床芯（マチの裏）、尾錠20mm 1、バネホック中2組",
    level="★★★★", status="候補", fav=False, arch=False, tags=["コーヒー"],
    memo="純正は 19,800円（楽天市場の並行輸入品、2026-11-30のGoogleショッピング表示）。",
    pattern="pat/147.svg",
    parts=[["①外パネル", f"{W}×{H}（角R{R}）", "2", "1.5mm"], ["②3方マチ（片側）", f"{L3}×{half}", "2", "1.5mm＋床芯"], ["③底マチ", f"{Lb}×{D}", "1", "1.5mm"],
           ["④取っ手", "24×320", "2", "1.5mm"], ["⑤取っ手のタブ", "34×42", "4", "1.5mm"], ["⑥ミル留めベルト", "20×150", "2", "1.5mm"],
           ["⑦ジャー入れ", "70×110（筒）", "1", "1.0mm"], ["⑧ふたの内ポケット", "180×130", "1", "1.0mm"], ["内貼り（任意）", "①と同じ形", "2", "0.8mm"],
           ["⑨留めベルト", "230×20", "1", "2.0mm"], ["⑩尾錠タブ", "60×20", "1", "1.5mm"], ["尾錠", "20mm", "1", "-"], ["バネホック", "中", "2組", "-"]],
    patnote=f"写真で立体確認済み（{DATE}）。①外パネルに⑤タブと④取っ手を先に付ける（×縫い）、後ろの内側に⑥⑦、前の内側に⑧を縫う 後ろの上に⑨の根元、前の上に⑩を縫う ②3方マチ2本の裏に床芯を貼り、合わせ口になる長辺のコバを先に磨く ③②の両端を③底マチの左右の端に縫う（③の半分ずつが前後のトレーの底になる） ④②＋③を外パネル2枚にそれぞれ縫ってトレー2つにする（角Rはマチを曲げながら）。閉じて口が合うか確かめる。寸法は推定。",
    reviewed=DATE)
json.dump(item, open(os.path.join(ROOT, "data_travel.json"), "w"), ensure_ascii=False, indent=1)
print(L3, Lb)
