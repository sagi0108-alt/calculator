"""
Political caricature GIF: Eyal Zamir (IDF Chief of Staff) pulling Netanyahu's lapel.
Generates caricature.gif in the current directory.
"""

import math
from PIL import Image, ImageDraw, ImageFont

WIDTH, HEIGHT = 500, 400
FRAMES = 24
BG_COLOR = (240, 235, 220)


def ease(t):
    """Smooth sine easing, t in [0,1] -> [0,1]"""
    return (1 - math.cos(math.pi * t)) / 2


def draw_figure(draw, cx, cy, scale, is_military, lean_x=0):
    """Draw a simplified caricature figure."""
    # --- Body ---
    if is_military:
        suit_color = (80, 100, 70)       # olive green uniform
        shirt_color = (100, 120, 90)
        btn_color = (180, 160, 80)       # gold buttons
    else:
        suit_color = (40, 40, 60)        # dark navy suit
        shirt_color = (230, 230, 230)    # white shirt
        btn_color = (180, 40, 40)        # red tie

    s = scale
    lx = lean_x  # horizontal lean offset

    # Legs
    draw.rectangle([cx - 18*s + lx, cy + 70*s, cx - 5*s + lx, cy + 130*s], fill=suit_color)
    draw.rectangle([cx + 5*s + lx,  cy + 70*s, cx + 18*s + lx, cy + 130*s], fill=suit_color)

    # Shoes
    draw.ellipse([cx - 22*s + lx, cy + 120*s, cx - 2*s + lx, cy + 135*s], fill=(30, 20, 10))
    draw.ellipse([cx + 2*s + lx,  cy + 120*s, cx + 22*s + lx, cy + 135*s], fill=(30, 20, 10))

    # Torso
    draw.rectangle([cx - 22*s + lx, cy + 10*s, cx + 22*s + lx, cy + 75*s], fill=suit_color)

    # Shirt / lapels
    draw.polygon([
        (cx - 5*s + lx, cy + 10*s),
        (cx + 5*s + lx, cy + 10*s),
        (cx + 3*s + lx, cy + 50*s),
        (cx - 3*s + lx, cy + 50*s),
    ], fill=shirt_color)

    # Lapels
    draw.polygon([
        (cx - 22*s + lx, cy + 10*s),
        (cx - 5*s + lx,  cy + 10*s),
        (cx - 2*s + lx,  cy + 30*s),
        (cx - 18*s + lx, cy + 35*s),
    ], fill=(suit_color[0]+20, suit_color[1]+20, suit_color[2]+20))
    draw.polygon([
        (cx + 22*s + lx, cy + 10*s),
        (cx + 5*s + lx,  cy + 10*s),
        (cx + 2*s + lx,  cy + 30*s),
        (cx + 18*s + lx, cy + 35*s),
    ], fill=(suit_color[0]+20, suit_color[1]+20, suit_color[2]+20))

    if is_military:
        # Rank insignia bars on shoulders
        for i in range(3):
            draw.rectangle([
                cx - 22*s + lx + i*6*s, cy + 10*s,
                cx - 17*s + lx + i*6*s, cy + 16*s
            ], fill=btn_color)
            draw.rectangle([
                cx + 17*s + lx - i*6*s, cy + 10*s,
                cx + 22*s + lx - i*6*s, cy + 16*s
            ], fill=btn_color)
    else:
        # Tie
        draw.polygon([
            (cx - 3*s + lx, cy + 15*s),
            (cx + 3*s + lx, cy + 15*s),
            (cx + 4*s + lx, cy + 45*s),
            (cx,             cy + 55*s),
            (cx - 4*s + lx, cy + 45*s),
        ], fill=btn_color)
        # Buttons
        for i in range(3):
            draw.ellipse([cx - 2*s + lx, cy + 55*s + i*7*s,
                          cx + 2*s + lx, cy + 59*s + i*7*s], fill=(60, 60, 80))

    # Neck
    draw.rectangle([cx - 8*s + lx, cy - 5*s, cx + 8*s + lx, cy + 12*s], fill=(220, 180, 140))

    # Head
    head_color = (230, 190, 150)
    draw.ellipse([cx - 20*s + lx, cy - 50*s, cx + 20*s + lx, cy + 5*s], fill=head_color)

    if is_military:
        # Military cap (beret-like)
        draw.ellipse([cx - 22*s + lx, cy - 58*s, cx + 22*s + lx, cy - 40*s], fill=(70, 90, 60))
        draw.ellipse([cx - 15*s + lx, cy - 65*s, cx + 10*s + lx, cy - 48*s], fill=(70, 90, 60))
        # Insignia on cap
        draw.ellipse([cx - 5*s + lx, cy - 60*s, cx + 5*s + lx, cy - 50*s], fill=(200, 160, 50))
        # Short dark hair / stubble suggestion
        draw.arc([cx - 20*s + lx, cy - 50*s, cx + 20*s + lx, cy + 5*s],
                 start=200, end=340, fill=(60, 40, 30), width=max(1, int(3*s)))
        # Determined expression: straight mouth
        draw.arc([cx - 8*s + lx, cy - 15*s, cx + 8*s + lx, cy - 5*s],
                 start=0, end=180, fill=(120, 80, 60), width=max(1, int(2*s)))
    else:
        # Netanyahu: bald on top, white fringe on sides
        draw.arc([cx - 20*s + lx, cy - 50*s, cx + 20*s + lx, cy + 5*s],
                 start=150, end=30, fill=(220, 215, 210), width=max(1, int(6*s)))
        # Prominent jaw / chin
        draw.ellipse([cx - 15*s + lx, cy - 10*s, cx + 15*s + lx, cy + 12*s], fill=head_color)
        # Surprised / pulled expression: open mouth
        draw.arc([cx - 8*s + lx, cy - 18*s, cx + 8*s + lx, cy - 8*s],
                 start=0, end=180, fill=(80, 40, 30), width=max(1, int(2*s)))
        draw.ellipse([cx - 5*s + lx, cy - 17*s, cx + 5*s + lx, cy - 9*s],
                     fill=(160, 80, 80))  # open mouth

    # Eyes
    draw.ellipse([cx - 12*s + lx, cy - 35*s, cx - 5*s + lx, cy - 28*s], fill=(255, 255, 255))
    draw.ellipse([cx + 5*s + lx,  cy - 35*s, cx + 12*s + lx, cy - 28*s], fill=(255, 255, 255))
    draw.ellipse([cx - 10*s + lx, cy - 33*s, cx - 6*s + lx, cy - 29*s], fill=(40, 30, 20))
    draw.ellipse([cx + 6*s + lx,  cy - 33*s, cx + 10*s + lx, cy - 29*s], fill=(40, 30, 20))

    # Eyebrows
    if is_military:
        draw.line([cx - 13*s + lx, cy - 38*s, cx - 4*s + lx, cy - 37*s],
                  fill=(50, 35, 20), width=max(1, int(2*s)))
        draw.line([cx + 4*s + lx,  cy - 37*s, cx + 13*s + lx, cy - 38*s],
                  fill=(50, 35, 20), width=max(1, int(2*s)))
    else:
        # Raised eyebrows (surprised)
        draw.arc([cx - 14*s + lx, cy - 44*s, cx - 4*s + lx, cy - 34*s],
                 start=210, end=330, fill=(180, 170, 160), width=max(1, int(2*s)))
        draw.arc([cx + 4*s + lx,  cy - 44*s, cx + 14*s + lx, cy - 34*s],
                 start=210, end=330, fill=(180, 170, 160), width=max(1, int(2*s)))

    # Nose
    draw.ellipse([cx - 4*s + lx, cy - 26*s, cx + 4*s + lx, cy - 18*s], fill=(210, 170, 130))


def draw_zamir_arm(draw, zamir_cx, zamir_cy, s, target_x, target_y, t):
    """Draw Zamir's extended arm reaching/pulling Netanyahu's lapel."""
    # t in [0,1]: 0 = arm at side, 1 = arm fully extended and pulling

    arm_color = (80, 100, 70)
    hand_color = (220, 180, 140)

    shoulder_x = zamir_cx + 22*s
    shoulder_y = zamir_cy + 20*s

    # Elbow position interpolated
    elbow_x = shoulder_x + (target_x - shoulder_x) * 0.5 * t
    elbow_y = shoulder_y + 20*s * (1 - t) + (target_y - shoulder_y) * 0.5 * t

    # Hand tip
    hand_x = shoulder_x + (target_x - shoulder_x) * t
    hand_y = shoulder_y + (target_y - shoulder_y) * t

    line_w = max(2, int(6*s))

    draw.line([(shoulder_x, shoulder_y), (elbow_x, elbow_y)], fill=arm_color, width=line_w)
    draw.line([(elbow_x, elbow_y), (hand_x, hand_y)], fill=arm_color, width=line_w)

    # Hand (small circle)
    hr = max(2, int(7*s))
    draw.ellipse([hand_x - hr, hand_y - hr, hand_x + hr, hand_y + hr], fill=hand_color)

    # Grip lines on lapel when pulling
    if t > 0.6:
        alpha = (t - 0.6) / 0.4
        lw = max(1, int(2*s))
        for i in range(3):
            gx = int(hand_x - 4*s + i*3*s)
            draw.line([(gx, int(hand_y - 5*s)), (gx, int(hand_y + 5*s))],
                      fill=(50, 50, 50), width=lw)


def make_frame(frame_idx):
    t_raw = frame_idx / FRAMES
    # Oscillate: 0->1->0 over the full cycle
    if t_raw < 0.5:
        t = ease(t_raw * 2)        # 0 -> 1 (reaching & pulling)
    else:
        t = ease((1 - t_raw) * 2)  # 1 -> 0 (releasing)

    img = Image.new("RGB", (WIDTH, HEIGHT), BG_COLOR)
    draw = ImageDraw.Draw(img)

    # Background gradient hint
    for y in range(HEIGHT):
        r = int(BG_COLOR[0] - y * 0.05)
        g = int(BG_COLOR[1] - y * 0.04)
        b = int(BG_COLOR[2] - y * 0.03)
        draw.line([(0, y), (WIDTH, y)], fill=(max(0,r), max(0,g), max(0,b)))

    # Ground line
    draw.rectangle([0, HEIGHT - 30, WIDTH, HEIGHT], fill=(180, 160, 120))
    draw.line([(0, HEIGHT - 30), (WIDTH, HEIGHT - 30)], fill=(140, 120, 90), width=2)

    s = 1.0  # scale factor

    # Netanyahu is on the right, leaning left as he's pulled
    bibi_cx = 330
    bibi_cy = 230
    lean = int(-18 * t)  # leans left when pulled

    draw_figure(draw, bibi_cx, bibi_cy, s, is_military=False, lean_x=lean)

    # Zamir is on the left
    zamir_cx = 160
    zamir_cy = 220

    draw_figure(draw, zamir_cx, zamir_cy, s, is_military=True, lean_x=0)

    # Zamir's right arm reaches toward Netanyahu's left lapel
    lapel_x = bibi_cx - 18 + lean
    lapel_y = bibi_cy + 25
    draw_zamir_arm(draw, zamir_cx, zamir_cy, s, lapel_x, lapel_y, t)

    # Motion lines (speed lines) when pulling hard
    if t > 0.5:
        alpha = (t - 0.5) / 0.5
        line_color = (160, 140, 110)
        for i in range(5):
            x1 = bibi_cx + lean + 25 + i * 8
            draw.line([(x1, bibi_cy - 20 + i*5), (x1 + int(20*alpha), bibi_cy - 20 + i*5)],
                      fill=line_color, width=1)

    # Labels in Hebrew
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 14)
        font_small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 11)
    except Exception:
        font = ImageFont.load_default()
        font_small = font

    draw.text((zamir_cx - 40, bibi_cy + 140), "אייל זמיר", font=font, fill=(30, 60, 30))
    draw.text((zamir_cx - 25, bibi_cy + 155), 'רמטכ"ל', font=font_small, fill=(60, 80, 60))

    draw.text((bibi_cx - 45, bibi_cy + 140), "בנימין נתניהו", font=font, fill=(30, 30, 60))
    draw.text((bibi_cx - 30, bibi_cy + 155), "ראש הממשלה", font=font_small, fill=(60, 60, 80))

    # Title
    draw.text((WIDTH//2 - 100, 10), "קריקטורה פוליטית", font=font, fill=(80, 60, 40))

    return img


def main():
    print("Generating frames...")
    frames = [make_frame(i) for i in range(FRAMES)]
    print(f"Saving caricature.gif ({FRAMES} frames)...")
    frames[0].save(
        "caricature.gif",
        save_all=True,
        append_images=frames[1:],
        loop=0,
        duration=80,
        optimize=False,
    )
    print("Done! caricature.gif created.")


if __name__ == "__main__":
    main()
