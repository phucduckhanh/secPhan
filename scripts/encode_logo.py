"""Encode sampled PNG pixels into Pine table cells. Original asset remains unchanged."""
from pathlib import Path
from PIL import Image

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/'tradingview/assets/icon.png'
PINE=ROOT/'tradingview/secPhan.pine'
img=Image.open(SOURCE).convert('RGBA')
rows=[]
for y in range(32):
    row=''
    for x in range(32):
        r,g,b,a=img.getpixel((min(img.width-1,int((x+.5)*img.width/32)),min(img.height-1,int((y+.5)*img.height/32))))
        row += '---' if a<128 else ''.join(format(round(c/17),'x') for c in (r,g,b))
    rows.append(row)
block='''// 7. LOGO: original PNG sampled into 32x32 RGB444 cells; no external library/network.
f_hex(string s) => str.pos("0123456789abcdef", s) * 17
var table copyright = table.new(position.bottom_center, 32, 33, bgcolor = color.new(color.black, 100), border_width = 0)
if barstate.isfirst
    copyright.merge_cells(0, 32, 31, 32)
    if showLogo
        pixels = array.from(\n'''+',\n'.join('         "'+r+'"' for r in rows)+''')
        for y = 0 to 31
            for x = 0 to 31
                string px = str.substring(pixels.get(y), x * 3, x * 3 + 3)
                color c = px == "---" ? color.new(color.black, 100) : color.rgb(f_hex(str.substring(px, 0, 1)), f_hex(str.substring(px, 1, 2)), f_hex(str.substring(px, 2, 3)))
                copyright.cell(x, y, "", width = 0.18, height = 0.29, bgcolor = c)
    copyright.cell(0, 32, "secPhan v1.3.0 · © 2026 @phucduckhanh", text_size = size.small, text_color = cText, bgcolor = cPanel, tooltip = "Logo gốc do người dùng cung cấp. Bảo lưu mọi quyền. Chỉ báo kỹ thuật độc lập.")
'''
s=PINE.read_text(encoding='utf-8'); marker='// 7. LOGO:'
if marker in s: s=s[:s.index(marker)]
PINE.write_text(s.rstrip()+'\n\n'+block,encoding='utf-8')
print('Encoded',len(rows)*32,'cells; asset',img.size,img.mode)
