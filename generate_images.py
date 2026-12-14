#!/usr/bin/env python3
"""Generate the 3 sample diagram images with PIL. Original, simple drawings."""
import os
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "library")
os.makedirs(OUT, exist_ok=True)

def font(size=20):
    try:
        return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)
    except Exception:
        return ImageFont.load_default()

# 1) Rainfall bar chart
months = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
values = [120, 60, 80, 90, 140, 210, 280, 260, 220, 180, 150, 130]
img = Image.new("RGB", (900, 520), "white"); d = ImageDraw.Draw(img)
d.text((30, 15), "Monthly rainfall (mm) - Camiguin (sample)", fill="black", font=font(24))
for i, (m, v) in enumerate(zip(months, values)):
    x = 60 + i * 68; h = int(v * 1.3); y = 450 - h
    d.rectangle([x, y, x + 45, 450], fill="#3a7bd5")
    d.text((x, 460), m, fill="black", font=font(16))
    d.text((x, y - 22), str(v), fill="black", font=font(14))
d.line([50, 450, 880, 450], fill="black", width=2)
img.save(os.path.join(OUT, "rainfall-chart.png"))

# 2) Evacuation route diagram
img = Image.new("RGB", (900, 520), "white"); d = ImageDraw.Draw(img)
d.text((30, 15), "Evacuation route (sample diagram)", fill="black", font=font(24))
d.rectangle([60, 200, 200, 300], outline="black", width=3); d.text((85, 235), "HOME", fill="black", font=font(22))
d.line([200, 250, 620, 250], fill="#2e9e4f", width=8)
d.polygon([(620, 250), (590, 235), (590, 265)], fill="#2e9e4f")
d.text((300, 210), "Maple Lane ->", fill="black", font=font(20))
d.rectangle([640, 180, 850, 320], outline="black", width=3)
d.text((665, 220), "COMMUNITY", fill="black", font=font(20)); d.text((690, 255), "HALL", fill="black", font=font(20))
d.text((665, 290), "(meeting point)", fill="black", font=font(16))
d.rectangle([60, 380, 300, 430], outline="red", width=3); d.text((75, 395), "BLOCKED ROAD - AVOID", fill="red", font=font(16))
img.save(os.path.join(OUT, "evacuation-route.png"))

# 3) Camera settings cheat diagram
img = Image.new("RGB", (900, 520), "white"); d = ImageDraw.Draw(img)
d.text((30, 15), "Camera settings cheat sheet (sample)", fill="black", font=font(24))
rows = [("Fast motion", "Shutter 1/1000 s"), ("Portrait", "Aperture f/1.8"), ("Landscape", "f/11, ISO 100")]
for i, (a, b) in enumerate(rows):
    y = 80 + i * 130
    d.rectangle([50, y, 850, y + 100], outline="black", width=2)
    d.text((70, y + 35), a, fill="black", font=font(24))
    d.text((380, y + 35), b, fill="#3a7bd5", font=font(24))
img.save(os.path.join(OUT, "camera-settings-cheat.png"))
print("generated 3 images in", OUT)
