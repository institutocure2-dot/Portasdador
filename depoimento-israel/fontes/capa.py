from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import numpy as np
D = "/tmp/claude-0/s/203195588475/scratchpad"
W, H = 1080, 1920
RED = (188, 32, 32); GRAF = (28, 28, 34); OFF = (243, 242, 239); GRAY = (95, 95, 102)
F = "/usr/share/fonts/opentype/inter/"
def font(n, s): return ImageFont.truetype(n if n.startswith("/") else F + n, s)

# --- photo: zoom on the smile, face in the upper area
src = Image.open(f"{D}/capa/f_160.9.png").convert("RGB")      # 2160x3840
z = 1.35; cw, ch = int(2160 / z), int(3840 / z)
x0 = max(0, min(2160 - cw, int(830 - cw * 0.40))); y0 = max(0, min(3840 - ch, int(1480 - ch * 0.20)))
img = src.crop((x0, y0, x0 + cw, y0 + ch)).resize((W, H), Image.LANCZOS)
img = ImageEnhance.Contrast(img).enhance(1.06); img = ImageEnhance.Color(img).enhance(1.10)
img = img.convert("RGBA")

# --- white translucent mask: soft gradient from mid-frame down
mask = np.zeros((H, W), np.float32)
y = np.arange(H)[:, None]
g0, g1 = 760, 1000
mask[:] = np.clip((y - g0) / (g1 - g0), 0, 1) * 0.90
mask = np.maximum(mask, 0.10)                                    # light veil over the whole photo
white = Image.new("RGBA", (W, H), OFF + (0,)); white.putalpha(Image.fromarray((mask * 255).astype(np.uint8)))
img = Image.alpha_composite(img, white)

d = ImageDraw.Draw(img)
def spaced(xy, text, f, fill, sp):
    x, yy = xy
    for c in text:
        d.text((x, yy), c, font=f, fill=fill); x += d.textlength(c, font=f) + sp
    return x

# --- top: handle on a small red pill
fh = font("Inter-ExtraBold.otf", 34)
tw = d.textlength("@dr.viniciusamaral", font=fh)
d.rounded_rectangle((60, 70, 60 + tw + 44, 70 + 62), 31, fill=RED + (235,))
d.text((82, 79), "@dr.viniciusamaral", font=fh, fill=(255, 255, 255))

# --- logo above the text block
logo = Image.open("/root/.claude/uploads/6a0b96f5-18d9-5df4-b3e0-3ef6f71911c1/e3b4db40-image.png").convert("RGBA")
logo = logo.crop(logo.getbbox()); lh = 150; logo = logo.resize((int(logo.width * lh / logo.height), lh), Image.LANCZOS)
LX, LY = 80, 900
img.alpha_composite(logo, (LX, LY))
fk = font("Inter-ExtraBold.otf", 30)
spaced((LX + logo.width + 26, LY + 38), "MÉTODO", fk, GRAF, 7)
spaced((LX + logo.width + 26, LY + 80), "CURE", fk, RED, 7)

# --- kicker + bar
yk = 1085
spaced((80, yk), "DEPOIMENTO REAL", font("Inter-ExtraBold.otf", 32), RED, 8)
d.rectangle((80, yk + 52, 80 + 96, yk + 62), fill=RED)

# --- title
ft = font("Inter-Black.otf", 104)
d.text((76, yk + 88), "4 anos com", font=ft, fill=GRAF)
d.text((76, yk + 200), "dor ciática", font=ft, fill=GRAF)
fs = font("/usr/share/fonts/truetype/liberation/LiberationSerif-BoldItalic.ttf", 124)
d.text((80, yk + 318), "a zero dor.", font=fs, fill=RED)

# --- footer
fsm = font("Inter-SemiBold.otf", 36)
d.text((82, yk + 488), "Israel, 37 anos  ·  vendedor de granito", font=fsm, fill=GRAY)
fb = font("Inter-ExtraBold.otf", 36)
bt = "▶  ASSISTA O DEPOIMENTO"
bw = d.textlength(bt, font=fb)
d.rounded_rectangle((80, 1840 - 80 - 10, 80 + bw + 70, 1840 - 10), 40, fill=GRAF)
d.text((115, 1840 - 80 + 8), bt, font=fb, fill=(255, 255, 255))

img.convert("RGB").save(f"{D}/capa/capa.png")
img.convert("RGB").save(f"{D}/capa/capa.jpg", quality=95)
# preview of the 3:4 profile-grid crop
img.convert("RGB").crop((0, 240, 1080, 1680)).save(f"{D}/capa/grade_3x4.png")
print("ok")
