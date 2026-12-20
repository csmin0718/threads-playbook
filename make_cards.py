#!/usr/bin/env python3
"""Editorial luxury card generator for The Faceless Threads Playbook.
Writes:
  og-card.png         1200x630  English OG
  og-card-ko.png      1200x630  Korean OG
  card-ko-promo.png   1080x1080 Korean promo
  card-editorial-en.png 1080x1080 English social
  card-formd-week.png 1080x1080 English data card (real Form D week numbers)
"""
from PIL import Image, ImageDraw, ImageFont

F = '/workspace/tmp/fonts/'
P_700 = F + 'PlayfairDisplay-700.ttf'
P_700I = F + 'PlayfairDisplay-700i.ttf'
P_900 = F + 'PlayfairDisplay-900.ttf'
C_600 = F + 'CormorantGaramond-600.ttf'
C_500I = F + 'CormorantGaramond-500i.ttf'
I_400 = F + 'Inter-400.ttf'
I_600 = F + 'Inter-600.ttf'
I_700 = F + 'Inter-700.ttf'
I_800 = F + 'Inter-800.ttf'
KS_700 = F + 'NotoSerifKR-700.ttf'
KS_900 = F + 'NotoSerifKR-900.ttf'
KG_600 = F + 'NotoSerifKR-600.ttf'
KN_400 = F + 'NotoSansKR-400.ttf'
KN_500 = F + 'NotoSansKR-500.ttf'
KN_700 = F + 'NotoSansKR-700.ttf'

IVORY = (250, 247, 242)
CREAM = (255, 253, 249)
SAND = (244, 236, 228)
ESPRESSO = (36, 30, 28)
MUTED = (110, 97, 91)
ROSE = (154, 93, 78)
ROSE2 = (181, 116, 99)
BLUSH = (214, 178, 163)
CHAMPAGNE = (234, 217, 200)
HAIR = (232, 221, 211)


def font(path, size):
    return ImageFont.truetype(path, size)


def text_w(d, text, f, tracking=0):
    return sum(d.textlength(ch, font=f) + tracking for ch in text) - (tracking if text else 0)


def draw_tracked(d, x, y, text, f, fill, tracking=0):
    for ch in text:
        d.text((x, y), ch, font=f, fill=fill)
        x += d.textlength(ch, font=f) + tracking
    return x


def center_text(d, W, y, text, f, fill, tracking=0):
    w = text_w(d, text, f, tracking)
    if tracking:
        draw_tracked(d, (W - w) / 2, y, text, f, fill, tracking)
    else:
        d.text(((W - w) / 2, y), text, font=f, fill=fill)
    return y + f.size


def background(W, H, top_bar=True, frame=True):
    import numpy as np
    yy = np.linspace(0, 1, H)[:, None, None]
    xx = np.linspace(0, 1, W)[None, :, None]
    top = np.array([252, 249, 244], dtype=float)
    bottom = np.array([246, 240, 233], dtype=float)
    blush = np.array([241, 226, 214], dtype=float)
    base = top * (1 - yy) + bottom * yy
    base = np.broadcast_to(base, (H, W, 3)).copy()
    for cx, cy, sx, sy, amt in [(0.82, 0.95, 0.55, 0.55, 0.55), (0.08, 0.05, 0.5, 0.45, 0.22)]:
        dist = np.sqrt(((xx - cx) / sx) ** 2 + ((yy - cy) / sy) ** 2)
        t = np.clip(1 - dist, 0, 1) ** 2 * amt
        base = base * (1 - t) + blush * t
    img = Image.fromarray(np.clip(base, 0, 255).astype('uint8'), 'RGB')
    d = ImageDraw.Draw(img)
    if frame:
        m = int(min(W, H) * 0.038)
        d.rectangle([m, m, W - m, H - m], outline=HAIR, width=2)
        m2 = m + 10
        d.rectangle([m2, m2, W - m2, H - m2], outline=(244, 235, 226), width=1)
        # corner ornaments (rose small squares)
        for cx, cy in [(m, m), (W - m, m), (m, H - m), (W - m, H - m)]:
            d.rectangle([cx - 4, cy - 4, cx + 4, cy + 4], fill=ROSE2)
    if top_bar:
        d.rectangle([0, 0, W, 8], fill=ESPRESSO)
    return img, d


def ornament_rule(d, W, y, half=170, color=ROSE2):
    cx = W / 2
    d.line([(cx - half, y), (cx - 14, y)], fill=HAIR, width=2)
    d.line([(cx + 14, y), (cx + half, y)], fill=HAIR, width=2)
    d.polygon([(cx, y - 6), (cx + 6, y), (cx, y + 6), (cx - 6, y)], outline=color)
    d.ellipse([cx - 2, y - 2, cx + 2, y + 2], fill=color)


def label_center(d, W, y, text, f, fill, tracking=3.2):
    center_text(d, W, y, text, f, fill, tracking)


def make_og_en():
    W, H = 1200, 630
    img, d = background(W, H)
    # top small label row
    fl = font(I_600, 15)
    draw_tracked(d, 92, 64, 'ISSUE 02  ·  THE VALUE LADDER EDITION', fl, ROSE2, 3.0)
    draw_tracked(d, W - 92 - text_w(d, 'VOL. 2026', fl, 3.0), 64, 'VOL. 2026', fl, MUTED, 3.0)
    d.line([(92, 96), (W - 92, 96)], fill=HAIR, width=2)

    # kicker
    fk = font(I_700, 17)
    center_text(d, W, 122, 'FACE-LESS  ·  THREADS  ·  DAILY SALES', fk, ROSE, 4.5)

    # title
    f1 = font(P_900, 92)
    center_text(d, W, 156, 'The Faceless', f1, ESPRESSO)
    f2 = font(P_700I, 94)
    center_text(d, W, 250, 'Threads Playbook', f2, ROSE)

    ornament_rule(d, W, 372)

    fs = font(C_600, 39)
    center_text(d, W, 388, 'Turn simple text posts into views — and daily sales.', fs, ESPRESSO)

    # tier ribbon
    fy = 452
    tiers = [('FREE', 'Starter Kit'), ('$19', 'Mini-Pack'), ('$47', 'Playbook'), ('$97', 'VIP System'), ('$79/mo', 'Pro Data')]
    tw = 172
    total = tw * len(tiers) + 14 * (len(tiers) - 1)
    x = (W - total) / 2
    ft = font(P_700, 27)
    ft2 = font(I_600, 12)
    for i, (num, lab) in enumerate(tiers):
        bx = x + i * (tw + 14)
        fill = ESPRESSO if i == 2 else None
        d.rounded_rectangle([bx, fy, bx + tw, fy + 60], radius=30, fill=fill, outline=(ESPRESSO if i != 2 else ESPRESSO), width=2)
        col = IVORY if i == 2 else ESPRESSO
        sub = (245, 236, 228) if i == 2 else MUTED
        wnum = text_w(d, num, ft)
        # center within box
        cx = bx + tw / 2
        d.text((cx - wnum / 2, fy + 5), num, font=ft, fill=col)
        wlab = text_w(d, lab.upper(), ft2, 1.4)
        draw_tracked(d, cx - wlab / 2, fy + 38, lab.upper(), ft2, sub, 1.4)
        x = x

    # footer url
    d.line([(92, 540), (W - 92, 540)], fill=HAIR, width=2)
    fu = font(I_600, 16)
    draw_tracked(d, 92, 556, 'CSMIN0718.GITHUB.IO/THREADS-PLAYBOOK', fu, ESPRESSO, 2.6)
    fr = font(I_600, 15)
    lab = 'FREE STARTER KIT INSIDE'
    draw_tracked(d, W - 92 - text_w(d, lab, fr, 2.4), 557, lab, fr, ROSE, 2.4)

    img.save('/workspace/threads-playbook/og-card.png', optimize=True)
    print('og-card.png', img.size)


def make_og_ko():
    W, H = 1200, 630
    img, d = background(W, H)
    fl = font(KN_500, 14)
    draw_tracked(d, 92, 56, 'ISSUE 02  ·  스레드 성장 · 수익화 플레이북', fl, ROSE2, 2.2)
    lab = 'VOL. 2026'
    draw_tracked(d, W - 92 - text_w(d, lab, font(I_600, 14), 3.0), 56, lab, font(I_600, 14), MUTED, 3.0)
    d.line([(92, 86), (W - 92, 86)], fill=HAIR, width=2)

    fk = font(KN_700, 16)
    center_text(d, W, 106, '얼굴 없이 · 짧은 글로 · 매일 파는 구조', fk, ROSE, 3.4)

    f1 = font(KS_900, 80)
    center_text(d, W, 138, '포 페이스 스레드', f1, ESPRESSO)
    f2 = font(KS_700, 82)
    center_text(d, W, 228, '플레이북', f2, ROSE)
    f3 = font(P_700I, 30)
    center_text(d, W, 330, 'The Faceless Threads Playbook', f3, ESPRESSO)

    ornament_rule(d, W, 382)

    fs = font(KN_400, 22)
    center_text(d, W, 398, '무료 스타터 키트부터 $19 미니팩 · $47 플레이북 · $97 VIP까지', fs, MUTED)

    tiers = [('무료', 'STARTER'), ('$19', 'MINI-PACK'), ('$47', 'PLAYBOOK'), ('$97', 'VIP'), ('$79/월', 'PRO DATA')]
    fy = 446
    tw = 172
    total = tw * len(tiers) + 14 * (len(tiers) - 1)
    x = (W - total) / 2
    ft = font(P_700, 25)
    ftk = font(KN_700, 16)
    for i, (num, lab2) in enumerate(tiers):
        bx = x + i * (tw + 14)
        fill = ESPRESSO if i == 2 else None
        d.rounded_rectangle([bx, fy, bx + tw, fy + 60], radius=30, fill=fill, outline=ESPRESSO, width=2)
        col = IVORY if i == 2 else ESPRESSO
        sub = (245, 236, 228) if i == 2 else MUTED
        cx = bx + tw / 2
        has_kr = any('\uac00' <= ch <= '\ud7a3' for ch in num)
        numf = font(KN_700, 17) if has_kr else ft
        wnum = text_w(d, num, numf)
        d.text((cx - wnum / 2, fy + (12 if has_kr else 6)), num, font=numf, fill=col)
        wlab = text_w(d, lab2, font(I_600, 12), 1.6)
        draw_tracked(d, cx - wlab / 2, fy + 38, lab2, font(I_600, 12), sub, 1.6)

    d.line([(92, 540), (W - 92, 540)], fill=HAIR, width=2)
    fu = font(I_600, 14)
    draw_tracked(d, 92, 556, 'CSMIN0718.GITHUB.IO/THREADS-PLAYBOOK', fu, ESPRESSO, 2.2)
    r = '무료 스타터 키트 포함'
    wr = text_w(d, r, font(KN_500, 14), 1.2)
    draw_tracked(d, W - 92 - wr, 555, r, font(KN_500, 14), ROSE, 1.2)

    img.save('/workspace/threads-playbook/og-card-ko.png', optimize=True)
    print('og-card-ko.png', img.size)


def make_promo_ko():
    S = 1080
    img, d = background(S, S, top_bar=True, frame=True)
    draw_tracked(d, 96, 78, 'N° 02  ·  EDITORIAL EDITION', font(I_600, 15), ROSE2, 2.6)
    d.line([(96, 110), (S - 96, 110)], fill=HAIR, width=2)

    f1 = font(KS_900, 78)
    d.text((96, 140), '스레드로,', font=f1, fill=ESPRESSO)
    f2 = font(KS_700, 78)
    d.text((96, 238), '얼굴 없이,', font=f2, fill=ROSE)
    d.text((96, 336), '매일 파는 법.', font=f2, fill=ROSE)

    fa = font(P_700I, 36)
    d.text((100, 436), 'The Faceless Threads Playbook', font=fa, fill=ESPRESSO)

    d.line([(96, 500), (S - 96, 500)], fill=HAIR, width=2)

    fb = font(KN_400, 22)
    d.text((96, 518), '짧은 글 하나로 도달을 만들고, 댓글을 클릭과 판매로 바꾸는', font=fb, fill=MUTED)
    d.text((96, 552), '워크플로 툴킷. 무료 스타터 키트부터 시작하세요.', font=fb, fill=MUTED)

    tiers = [
        ('01', '무료 스타터 키트', '훅 10개 · 템플릿 1개 · 프롬프트 3개', 'FREE'),
        ('02', '훅 & AI 프롬프트 미니팩', '훅 150개 · 프롬프트 30개 · 템플릿 5개', '$19'),
        ('03', '포 페이스 스레드 플레이북', '6개 모듈 · 보너스 4종 · 엑셀 워크북', '$47'),
        ('04', 'VIP 시스템 — 한국어판 포함', '전부 + 자동화 마스터팩 · 90일 캘린더', '$97'),
        ('05', 'FormD Wire Pro', '매일 SEC 공시 데이터 피드 (월 구독)', '$79/월'),
    ]
    y = 612
    rowh = 66
    fnum = font(P_700I, 22)
    fname = font(KN_700, 21)
    fdesc = font(KN_400, 15)
    fprice = font(P_700, 25)
    fpricek = font(KN_700, 21)
    for i, (num, name, desc, price) in enumerate(tiers):
        hl = (i == 3)
        if hl:
            d.rounded_rectangle([84, y - 4, S - 84, y + rowh - 12], radius=14, fill=ESPRESSO)
        col_name = IVORY if hl else ESPRESSO
        col_desc = (225, 208, 196) if hl else MUTED
        col_num = (214, 178, 163) if hl else ROSE
        col_price = IVORY if hl else ROSE
        d.text((104, y + 4), num, font=fnum, fill=col_num)
        d.text((152, y), name, font=fname, fill=col_name)
        d.text((152, y + 30), desc, font=fdesc, fill=col_desc)
        pf = fpricek if any('\uac00' <= ch <= '\ud7a3' for ch in price) else fprice
        wp = text_w(d, price, pf)
        d.text((S - 108 - wp, y + 6), price, font=pf, fill=col_price)
        y += rowh

    d.line([(96, 970), (S - 96, 970)], fill=HAIR, width=2)
    draw_tracked(d, 96, 986, 'CSMIN0718.GITHUB.IO/THREADS-PLAYBOOK', font(I_600, 14), ESPRESSO, 2.0)
    note = '교육·워크플로 툴킷 · 투자 조언 아님'
    wn = text_w(d, note, font(KN_400, 13))
    d.text((S - 96 - wn, 986), note, font=font(KN_400, 13), fill=MUTED)

    img.save('/workspace/threads-playbook/card-ko-promo.png', optimize=True)
    print('card-ko-promo.png', img.size)


def make_social_en():
    S = 1080
    img, d = background(S, S)
    draw_tracked(d, 94, 92, 'N° 02  ·  THE VALUE LADDER EDITION', font(I_600, 15), ROSE2, 2.6)
    d.line([(94, 126), (S - 94, 126)], fill=HAIR, width=2)

    f1 = font(P_900, 96)
    d.text((92, 168), 'The Faceless', font=f1, fill=ESPRESSO)
    f2 = font(P_700I, 100)
    d.text((92, 282), 'Threads Playbook', font=f2, fill=ROSE)

    d.line([(94, 418), (S - 94, 418)], fill=HAIR, width=2)
    fs = font(C_600, 42)
    d.text((94, 438), 'Turn simple text posts into', font=fs, fill=ESPRESSO)
    d.text((94, 490), 'views — and daily sales.', font=fs, fill=ESPRESSO)

    rows = [
        ('01', 'FREE', 'Starter Kit', '10 hooks · 1 template · 3 AI prompts'),
        ('02', '$19', 'Mini-Pack', '150 hooks · 30 AI prompts · 5 templates'),
        ('03', '$47', 'The Playbook', '6 modules · 4 bonuses · Excel workbook'),
        ('04', '$97', 'VIP System', 'Everything + automation pack + Korean edition'),
        ('05', '$79/mo', 'FormD Wire Pro', 'Daily public SEC Form D data feed'),
    ]
    y = 586
    fn = font(P_700I, 22)
    fk = font(I_700, 18)
    fname = font(P_700, 27)
    fd = font(I_400, 15)
    fp = font(P_700, 30)
    for i, (num, price, name, desc) in enumerate(rows):
        hl = (i == 2)
        if hl:
            d.rounded_rectangle([84, y - 4, S - 84, y + 68], radius=14, fill=ESPRESSO)
        d.text((104, y + 6), num, font=fn, fill=(214, 178, 163) if hl else ROSE)
        d.text((160, y - 2), name, font=fname, fill=IVORY if hl else ESPRESSO)
        d.text((160, y + 32), desc, font=fd, fill=(225, 208, 196) if hl else MUTED)
        wp = text_w(d, price, fp if price != '$79/mo' else font(P_700, 24))
        d.text((S - 104 - wp, y + 10), price, font=fp if price != '$79/mo' else font(P_700, 24), fill=IVORY if hl else ROSE)
        if i < len(rows) - 1:
            d.line([(94, y + 74), (S - 94, y + 74)], fill=HAIR, width=1)
        y += 80

    d.line([(94, S - 82), (S - 94, S - 82)], fill=HAIR, width=2)
    draw_tracked(d, 94, S - 60, 'CSMIN0718.GITHUB.IO/THREADS-PLAYBOOK/EN', font(I_600, 15), ESPRESSO, 2.0)
    note = 'Educational & workflow toolkit — not investment advice'
    wn = text_w(d, note, font(I_400, 13))
    d.text((S - 94 - wn, S - 58), note, font=font(I_400, 13), fill=MUTED)

    img.save('/workspace/threads-playbook/card-editorial-en.png', optimize=True)
    print('card-editorial-en.png', img.size)


def make_data_card():
    S = 1080
    img, d = background(S, S)
    draw_tracked(d, 94, 92, 'PUBLIC DATA  ·  SEC EDGAR FORM D', font(I_600, 15), ROSE2, 2.6)
    d.line([(94, 126), (S - 94, 126)], fill=HAIR, width=2)

    # big numbers, editorial
    fnum = font(P_900, 168)
    d.text((88, 142), '1,669', font=fnum, fill=ESPRESSO)
    fl = font(P_700I, 62)
    d.text((94, 334), 'Form D filings.', font=fl, fill=ROSE)
    fl2 = font(P_700I, 62)
    d.text((94, 408), 'One week.', font=fl2, fill=ROSE)

    d.line([(94, 500), (S - 94, 500)], fill=HAIR, width=2)

    fbig = font(P_900, 120)
    d.text((88, 514), '$18.77B', font=fbig, fill=ROSE)
    fsub = font(C_600, 36)
    d.text((94, 668), 'stated in private offerings', font=fsub, fill=ESPRESSO)
    fdate = font(I_400, 20)
    text = 'DEC 12 – DEC 18, 2026'
    draw_tracked(d, 94, 714, text, font(I_600, 16), MUTED, 2.2)

    # four tiles as editorial figures
    tiles = [('1,059', 'new filings'), ('610', 'amendments'), ('647', 'pooled funds'), ('634', 'first-time managers')]
    x = 94
    y = 760
    tw = 214
    for i, (num, lab) in enumerate(tiles):
        bx = x + i * (tw + 14)
        d.rectangle([bx, y, bx + tw, y + 138], outline=HAIR, width=2, fill=CREAM)
        d.text((bx + 18, y + 14), num, font=font(P_700, 46), fill=ROSE if i == 0 else ESPRESSO)
        d.text((bx + 18, y + 84), lab, font=font(I_500 if False else I_400, 16), fill=MUTED)

    d.line([(94, S - 84), (S - 94, S - 84)], fill=HAIR, width=2)
    draw_tracked(d, 94, S - 62, 'CSMIN0718.GITHUB.IO/FORMD-WIRE', font(I_600, 15), ESPRESSO, 2.2)
    note = 'Public filings · Not investment advice'
    wn = text_w(d, note, font(I_400, 14))
    d.text((S - 94 - wn, S - 61), note, font=font(I_400, 14), fill=MUTED)

    img.save('/workspace/threads-playbook/card-formd-week.png', optimize=True)
    print('card-formd-week.png', img.size)


if __name__ == '__main__':
    make_og_en()
    make_og_ko()
    make_promo_ko()
    make_social_en()
    make_data_card()
