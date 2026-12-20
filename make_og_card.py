#!/usr/bin/env python3
"""Build og-card.png (1200x630) and card-formd-week.png (1080x1080)."""
import math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

BG = (11, 11, 11)
LIME = (200, 255, 0)
LIME2 = (180, 240, 0)
WHITE = (245, 245, 242)
MUTED = (168, 172, 176)
SANS_B = '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
SANS = '/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf'
MONO_B = '/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf'


def tracked_w(d, text, font, tracking=0):
    return sum(d.textlength(ch, font=font) + tracking for ch in text) - (tracking if text else 0)


def tracked(d, x, y, text, font, fill, tracking=0):
    for ch in text:
        d.text((x, y), ch, font=font, fill=fill)
        x += d.textlength(ch, font=font) + tracking
    return x


def fit_font(path, text, max_w, start, min_size=20):
    size = start
    while size > min_size:
        f = ImageFont.truetype(path, size)
        if ImageFont.truetype(path, size).getlength(text) <= max_w:
            return f
        size -= 2
    return ImageFont.truetype(path, min_size)


def wave_layer(size, amp, y_mid, color, width, phase, alpha, freq):
    layer = Image.new('RGBA', size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    pts = []
    W, H = size
    for x in range(0, W + 4, 4):
        y = y_mid + math.sin((x / W) * math.pi * freq + phase) * amp
        pts.append((x, y))
    d.line(pts, fill=color + (alpha,), width=width, joint='curve')
    return layer


def make_og():
    W, H = 1200, 630
    img = Image.new('RGB', (W, H), BG)
    # subtle background glow
    glow = Image.new('RGB', (W, H), BG)
    gd = ImageDraw.Draw(glow)
    for i in range(80, 0, -1):
        gd.ellipse([W / 2 - i * 9, 380 - i * 4, W / 2 + i * 9, 380 + i * 4], fill=(11 + i // 5, 12 + i // 5, 11))
    img = Image.blend(img, glow, 0.5)
    d = ImageDraw.Draw(img)

    # background faint waves
    for phase, y in [(-0.5, 150), (0.9, 205)]:
        img.paste(wave_layer((W, H), 26, y, (60, 62, 60), 2, phase, 120, 1.6), (0, 0), wave_layer((W, H), 26, y, (60, 62, 60), 2, phase, 120, 1.6))
    d = ImageDraw.Draw(img)

    # badge pill
    badge = 'GROW ON THREADS  ·  GET PAID'
    fb = ImageFont.truetype(SANS_B, 17)
    bw = tracked_w(d, badge, fb, 1.8)
    pad_x, ph = 26, 38
    bx = (W - bw - pad_x * 2) / 2
    by = 92
    d.rounded_rectangle([bx, by, bx + bw + pad_x * 2, by + ph], radius=ph / 2, fill=LIME)
    tracked(d, bx + pad_x, by + 11, badge, fb, (14, 14, 14), 1.8)

    # title
    line1 = 'THE FACELESS'
    line2 = 'THREADS PLAYBOOK'
    f1 = fit_font(SANS_B, line1, W - 110, 104)
    f2 = fit_font(SANS_B, line2, W - 110, 104)
    y1, y2 = 160, 262
    x1 = (W - d.textlength(line1, font=f1)) / 2
    x2 = (W - d.textlength(line2, font=f2)) / 2
    # tight shadow for punch
    d.text((x1 + 3, y1 + 4), line1, font=f1, fill=(0, 0, 0))
    d.text((x2 + 3, y2 + 4), line2, font=f2, fill=(0, 0, 0))
    d.text((x1, y1), line1, font=f1, fill=WHITE)
    d.text((x2, y2), line2, font=f2, fill=LIME)

    # subtitle
    sub = 'Turn simple text posts into views and daily sales'
    fs = fit_font(SANS, sub, W - 150, 30)
    d.text(((W - d.textlength(sub, font=fs)) / 2, 398), sub, font=fs, fill=(214, 216, 218))

    # bottom lime wave + faint waves
    for amp, ymid, col, wd, ph, al, fr in [(34, 520, (70, 72, 70), 2, 0.4, 150, 1.3), (26, 540, (46, 48, 46), 2, 2.2, 150, 1.1)]:
        l = wave_layer((W, H), amp, ymid, col, wd, ph, al, fr)
        img.paste(l, (0, 0), l)
    d = ImageDraw.Draw(img)
    l = wave_layer((W, H), 30, 548, LIME, 6, 1.2, 255, 1.25)
    img.paste(l, (0, 0), l)
    # small bottom labels
    d = ImageDraw.Draw(img)
    fl = ImageFont.truetype(MONO_B, 14)
    tracked(d, 40, 596, 'CSMIN0718.GITHUB.IO/THREADS-PLAYBOOK', fl, MUTED, 1.2)
    lab = '$47  ·  INSTANT DOWNLOAD'
    tracked(d, W - 40 - tracked_w(d, lab, fl, 1.2), 596, lab, fl, LIME2, 1.2)

    img.save('/workspace/threads-playbook/og-card.png', optimize=True)
    print('wrote og-card.png', img.size)

    # ---------- 1080x1080 data card ----------
    S = 1080
    c = Image.new('RGB', (S, S), (11, 11, 11))
    dc = ImageDraw.Draw(c)
    # top lime bar
    dc.rectangle([0, 0, S, 14], fill=LIME)
    # eyebrow
    fe = ImageFont.truetype(MONO_B, 25)
    tracked(dc, 70, 70, 'PUBLIC DATA  ·  SEC EDGAR FORM D', fe, LIME, 2.2)
    # headline
    fh = ImageFont.truetype(SANS_B, 92)
    dc.text((70, 138), '1,669', font=fh, fill=WHITE)
    fh2 = ImageFont.truetype(SANS_B, 64)
    dc.text((70, 248), 'Form D filings.', font=fh2, fill=WHITE)
    dc.text((70, 322), 'One week.', font=fh2, fill=LIME)
    # big stated capital
    dc.text((70, 452), '$18.77B', font=ImageFont.truetype(SANS_B, 118), fill=LIME)
    fsub = ImageFont.truetype(SANS, 36)
    dc.text((70, 590), 'stated in private offerings', font=fsub, fill=(210, 212, 215))
    dc.text((70, 636), 'Dec 12 – Dec 18, 2026', font=fsub, fill=MUTED)
    # stat tiles
    tiles = [('1,059', 'new filings'), ('610', 'amendments'), ('647', 'pooled funds'), ('634', 'first-time mgrs')]
    x = 70; y = 740; tw = 220; th = 150
    for i, (num, lab) in enumerate(tiles):
        dc.rounded_rectangle([x, y, x + tw, y + th], radius=18, fill=(22, 23, 22), outline=(54, 56, 52), width=2)
        dc.text((x + 20, y + 20), num, font=ImageFont.truetype(SANS_B, 50), fill=WHITE if i else LIME)
        dc.text((x + 20, y + 92), lab, font=ImageFont.truetype(SANS, 24), fill=MUTED)
        x += tw + 20
    # footer
    dc.rectangle([0, S - 92, S, S], fill=(16, 17, 16))
    ff = ImageFont.truetype(SANS_B, 26)
    dc.text((70, S - 62), 'csmin0718.github.io/threads-playbook', font=ImageFont.truetype(SANS_B, 26), fill=LIME)
    note = 'Public filings · Not investment advice'
    dc.text((S - 70 - dc.textlength(note, font=ImageFont.truetype(SANS, 22)), S - 58), note, font=ImageFont.truetype(SANS, 22), fill=MUTED)
    # lime wave accent
    lw = wave_layer((S, S), 18, 706, LIME, 5, 0.6, 255, 4.0)
    c.paste(lw, (0, 0), lw)
    c.save('/workspace/threads-playbook/card-formd-week.png', optimize=True)
    print('wrote card-formd-week.png', c.size)


if __name__ == '__main__':
    make_og()
