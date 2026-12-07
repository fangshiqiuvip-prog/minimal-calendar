from PIL import Image, ImageDraw, ImageChops

S = 512
def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))

# 背景：绿色渐变
top, bot = (0x3F, 0x8F, 0x6B), (0x7C, 0xC4, 0xA0)
bg = Image.new("RGB", (S, S))
d = ImageDraw.Draw(bg)
for y in range(S):
    d.line([(0, y), (S, y)], fill=lerp(top, bot, y / (S - 1)))

mask = Image.new("L", (S, S), 0)
ImageDraw.Draw(mask).rounded_rectangle([0, 0, S - 1, S - 1], radius=int(S * 0.215), fill=255)

img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
img.paste(bg, (0, 0), mask)

# 日历纸（白）
px0, py0, px1, py1 = int(S * 0.160), int(S * 0.235), int(S * 0.840), int(S * 0.845)
rad = int(S * 0.058)
page = Image.new("RGBA", (S, S), (0, 0, 0, 0))
ImageDraw.Draw(page).rounded_rectangle([px0, py0, px1, py1], radius=rad, fill=(255, 255, 255, 255))

# 纸张形状遮罩
pm = Image.new("L", (S, S), 0)
ImageDraw.Draw(pm).rounded_rectangle([px0, py0, px1, py1], radius=rad, fill=255)

# 顶部绿色横条：只保留纸张范围内的部分
hdr_h = int((py1 - py0) * 0.235)
hm = Image.new("L", (S, S), 0)
hmd = ImageDraw.Draw(hm)
hmd.rounded_rectangle([px0, py0, px1, py0 + hdr_h], radius=rad, fill=255)
hmd.rectangle([px0, py0 + hdr_h - rad, px1, py0 + hdr_h], fill=255)
hm = ImageChops.multiply(hm, pm)
page.paste(Image.new("RGBA", (S, S), (0x2C, 0x7A, 0x59, 255)), (0, 0), hm)

# 装订环
ring_w, ring_h = int(S * 0.034), int(S * 0.080)
pd = ImageDraw.Draw(page)
for cx in (int(S * 0.315), int(S * 0.685)):
    pd.rounded_rectangle([cx - ring_w // 2, py0 - ring_h // 2, cx + ring_w // 2, py0 + ring_h // 2],
                         radius=ring_w // 2, fill=(0xF3, 0xFA, 0xF6, 255))

img.alpha_composite(page)

# 日期格子 4x3
grid_top = py0 + hdr_h + int(S * 0.058)
cols, rows = 4, 3
cw, ch = int(S * 0.100), int(S * 0.082)
gapx, gapy = int(S * 0.048), int(S * 0.042)
inner_w = cols * cw + (cols - 1) * gapx
sx = (S - inner_w) // 2
lite = (0xD9, 0xEC, 0xE2, 255)
dark = (0x2C, 0x7A, 0x59, 255)
warm = (0xE2, 0x6D, 0x5C, 255)

fills = [lite] * 12
fills[1] = dark
fills[6] = warm
fills[10] = dark
gd = ImageDraw.Draw(img)
for i in range(12):
    r_, c_ = divmod(i, cols)
    x = sx + c_ * (cw + gapx)
    y = grid_top + r_ * (ch + gapy)
    gd.rounded_rectangle([x, y, x + cw, y + ch], radius=int(S * 0.017), fill=fills[i])

sizes = [(256, 256), (128, 128), (64, 64), (48, 48), (32, 32), (24, 24), (16, 16)]
img.save("calendar.ico", format="ICO", sizes=sizes)
img.resize((256, 256), Image.LANCZOS).save("icon-preview.png")

# 顺便导出一张深色任务栏下也能看清的预览
print("ok")
