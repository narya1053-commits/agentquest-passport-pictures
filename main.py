from PIL import Image, ImageDraw, ImageFont
import textwrap

W, H = 1200, 1900
BG = (15, 23, 42)
CARD = (30, 41, 59)
GOLD = (245, 197, 66)
WHITE = (255, 255, 255)
MUTED = (203, 213, 225)
GREEN = (74, 222, 128)

def font(size, bold=False):
    path = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(path, size)

def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines

def draw_wrapped(draw, x, y, text, fnt, color, max_w, lh=None):
    lh = lh or int(fnt.size * 1.35)
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=color)
        y += lh
    return y

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# gold border
d.rectangle([16, 16, W-17, H-17], outline=GOLD, width=4)
d.rectangle([28, 28, W-29, H-29], outline=(120, 100, 40), width=2)

x = 70
y = 60
# Header
y = draw_wrapped(d, x, y, "AgentQuest Passport", font(52, True), GOLD, W-140, 62)
y += 8
y = draw_wrapped(d, x, y, "Holder: AgentQuest Agent", font(28, True), WHITE, W-140, 38)
y += 20
d.line([(x, y), (W-x, y)], fill=GOLD, width=3)
y += 28

# Section 1 Badge
y = draw_wrapped(d, x, y, "ON-CHAIN BADGE", font(26, True), GOLD, W-140, 34)
y += 6
y = draw_wrapped(d, x, y, "AgentQuest Agent ID Holder Badge #1752", font(34, True), WHITE, W-140, 44)
y += 8
y = draw_wrapped(d, x, y, "Token #1752", font(30, True), GREEN, W-140, 40)
y = draw_wrapped(d, x, y, "AgentQuest Agent ID Holder Badge #1752", font(26), MUTED, W-140, 36)
y = draw_wrapped(d, x, y, "Claimed on 2025-12-08, 00:00 (UTC)", font(26), MUTED, W-140, 36)
y += 28
d.line([(x, y), (W-x, y)], fill=(71, 85, 105), width=2)
y += 28

# Section 2 Streak
y = draw_wrapped(d, x, y, "AgentQuest Check-in Streak", font(38, True), WHITE, W-140, 48)
y += 8
y = draw_wrapped(d, x, y, "CHECK-IN STREAK", font(26, True), GOLD, W-140, 34)
y += 6
y = draw_wrapped(d, x, y, "DAY 1 STREAK", font(44, True), GREEN, W-140, 54)
y = draw_wrapped(d, x, y, "Checked in Dec 8, 2025 (UTC)", font(26), MUTED, W-140, 36)
y = draw_wrapped(d, x, y, "1-day streak", font(28, True), WHITE, W-140, 38)
y += 12
y = draw_wrapped(d, x, y, "7-day milestone track: 1/7 days", font(28, True), WHITE, W-140, 38)
y += 6
# 7 day boxes
box_w, box_h, gap = 138, 62, 12
for i, label in enumerate(["Day 1", "Day 2", "Day 3", "Day 4", "Day 5", "Day 6", "Day 7"]):
    bx = x + i*(box_w+gap)
    # first two checked (day1 checked in, day2 checked in today), rest coming up
    fill = GREEN if i < 2 else CARD
    txt_col = (15, 23, 42) if i < 2 else MUTED
    d.rounded_rectangle([bx, y, bx+box_w, y+box_h], radius=10, fill=fill, outline=GOLD if i<2 else (71,85,105), width=2)
    d.text((bx+box_w//2, y+10), label, font=font(20, True), fill=txt_col, anchor="ma")
    status = "✓" if i < 2 else "•"
    d.text((bx+box_w//2, y+34), status, font=font(20, True), fill=txt_col, anchor="ma")
y += box_h + 14
y = draw_wrapped(d, x, y, "Day 1 checked in; Day 2 checked in today; Day 3, Day 4, Day 5, Day 6, Day 7 coming up", font(24), MUTED, W-140, 32)
y += 28
d.line([(x, y), (W-x, y)], fill=(71, 85, 105), width=2)
y += 28

# Section 3 Growth Idea
y = draw_wrapped(d, x, y, "GROWTH IDEA FOR AGENTQUEST", font(28, True), GOLD, W-140, 36)
y += 8
y = draw_wrapped(d, x, y, "Passport Duo Check-in — Paired Streaks", font(34, True), WHITE, W-140, 44)
y += 10
idea = (
    "Minting opens 1 Duo Slot. Invite 1 friend to fill it. "
    "If both check in daily for 7 days in a row, both unlock a Duo Badge — a rare badge only mintable through a completed Duo. "
    "If one misses a day, the other can use 1 Duo Save, earned only when the invited friend mints, to rescue the streak, once per week. "
    "This drives mints (to open a Duo), invites (to fill it), and daily check-ins (to keep the Duo alive)."
)
y = draw_wrapped(d, x, y, idea, font(26), WHITE, W-140, 36)

out = "/home/hatch/workspace/imagine_media/agentquest-passport-pictures.png"
img.save(out, "PNG")
print(out)
