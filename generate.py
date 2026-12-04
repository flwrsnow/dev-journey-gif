from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageEnhance, ImageFilter
from math import sin, pi, cos
from argparse import ArgumentParser
from pathlib import Path
from random import Random
from urllib.parse import quote

import yaml

root = Path(__file__).resolve().parent
parser = ArgumentParser(description="Turn three learning milestones into a pixel-art GIF.")
parser.add_argument("config", type=Path)
parser.add_argument("--output", type=Path, default=Path("dev-journey.gif"))
args = parser.parse_args()
try:
    config = yaml.safe_load(args.config.read_text(encoding="utf-8"))
    name = config["name"]
    stages = config["stages"]
    if not isinstance(stages, list) or len(stages) != 3:
        raise ValueError("provide exactly three stages")
    fields = [(name, 24)] + [(stage[key], limit) for stage in stages
                            for key, limit in (("skill", 20), ("learned", 32))]
    for value, limit in fields:
        if not isinstance(value, str) or not value.strip() or not value.isascii() or not value.isprintable() or len(value) > limit:
            raise ValueError(f"use 1–{limit} printable ASCII characters per field")
    if args.output.suffix.lower() != ".gif":
        raise ValueError("output filename must end in .gif")
except (OSError, ValueError, KeyError, TypeError, yaml.YAMLError) as error:
    parser.error(str(error))

background = Image.open(root / "assets/cliffs.png").convert("RGB").resize((900, 300))
cool = ImageOps.colorize(ImageOps.grayscale(background), "#122032",
                         "#a8bed6", mid="#4a617c")
background = Image.blend(background, cool, .92)
title = ImageFont.load_default(size=20)
small = ImageFont.load_default(size=14)
sheet = Image.open(root / "assets/black-cat.png").convert("RGBA")
poses = []
for row in range(2):
    for col in range(3):
        tile = sheet.crop((col*sheet.width//3, row*sheet.height//2,
                          (col+1)*sheet.width//3, (row+1)*sheet.height//2))
        tile.putalpha(tile.getchannel("A").point(lambda a: a if a >= 100 else 0))
        tile = tile.crop(tile.getchannel("A").getbbox())
        scale = 96 / (sheet.width / 3)
        tile = tile.resize((round(tile.width*scale),round(tile.height*scale)),
                           Image.Resampling.NEAREST)
        tile = ImageEnhance.Brightness(tile).enhance(1.35)
        pose = Image.new("RGBA",(tile.width+4,tile.height+4))
        pose.paste(tile,(2,2))
        outline = pose.getchannel("A").filter(ImageFilter.MaxFilter(3))
        rim = Image.new("RGBA",pose.size,"#758ba3")
        rim.putalpha(outline)
        poses.append(Image.alpha_composite(rim,pose))
random = Random(15)
snippets = (
    (("const", "#c6b5f4"), (" el ", "#afd4f2"), ("=", "#dee6f0")),
    (("class", "#c6b5f4"), (" App", "#8fdacf")),
    (("return", "#c6b5f4"), (" true", "#ebcfa1")),
    (("el.", "#afd4f2"), ("querySelector", "#8fdacf"), ("()", "#dee6f0")),
    (("<main>", "#afd4f2"),),
    (("display", "#8fdacf"), (": ", "#dee6f0"), ("grid", "#ebcfa1")),
    (("new", "#c6b5f4"), (" App()", "#afd4f2")),
)
snow = [(random.randrange(875), random.randrange(171), random.uniform(.35, 1.1),
         random.choice(snippets)) for _ in range(16)]
snow_font = ImageFont.load_default(size=11)
stops = [(left, checkpoint, stage["skill"], stage["learned"])
         for (left, checkpoint), stage in zip(((25,120),(315,450),(617,784)), stages)]

def fitted_font(label, size):
    font = ImageFont.load_default(size=size)
    while font.getlength(label) > 231:
        size -= 1
        font = ImageFont.load_default(size=size)
    return font

stage_fonts = [(fitted_font(heading,20),fitted_font(subtitle,14))
               for _,_,heading,subtitle in stops]
segments = [(50,120,0,9), (120,120,0,14), (120,225,0,10),
            (225,318,65,12), (318,450,0,11), (450,450,0,16),
            (450,577,0,11), (577,675,65,12), (675,784,0,10),
            (784,784,0,22)]
frames = []

for a,b,arc,count in segments:
    for i in range(count):
        t = i / max(1,count-1)
        x, y = round(a + (b-a)*t), round(195 - arc*4*t*(1-t))
        frame = background.copy()
        d = ImageDraw.Draw(frame)
        for sx,sy,speed,tokens in snow:
            n = len(frames)
            px = sx + round(3*sin(n/20+sy))
            py = 34 + (sy+round(n*speed))%150
            for token, color in tokens:
                d.text((px,py), token, font=snow_font, fill=color,
                       stroke_width=1, stroke_fill="#3a4c66")
                px += d.textlength(token, font=snow_font)
        d.text((24,18), f"{name} / DEV JOURNEY", font=title, fill="#edf4ff",
               stroke_width=2, stroke_fill="#0e1929")
        for j,(left, checkpoint, heading, subtitle) in enumerate(stops):
            active = x + 1 >= checkpoint
            d.rounded_rectangle((left,219,left+255,277), radius=6,
                                fill="#101b2a", outline="#80b0d1" if active else "#46576c", width=2)
            d.text((left+12,228), heading, font=stage_fonts[j][0], fill="#dceeff" if active else "#b4c1d2")
            d.text((left+12,253), subtitle, font=stage_fonts[j][1], fill="#e2eaf3")
        encounters = [
            (65, 326, 155, "01", "#9cecff"),
            (345, 558, 480, "02", "#ffd79a"),
            (565, 820, 650, "03", "#efaaff"),
        ]
        for start, end, bx, number, tint in encounters:
            if start <= x <= end:
                d.rounded_rectangle((bx-18,49,bx+18,73),radius=4,fill="#101b2a",outline=tint)
                d.text((bx,61),number,font=small,fill=tint,anchor="mm")
        if arc:
            pose_index = 2 if t < .10 else 4 if t > .88 else 3
            tilt = round(13*cos(pi*t))
            stretch = .9 if pose_index == 2 else .94 if pose_index == 4 else 1
            bob = 0
        elif a == b:
            pose_index, tilt, stretch, bob = 2, 0, .89 + .025*sin(i*pi/10), 0
        else:
            gait = (x % 36) / 36
            pose_index = 0 if .20 <= gait < .70 else 1
            tilt = round(3*sin(2*pi*gait))
            stretch = 1 - .07*(1+cos(2*pi*gait))/2
            bob = 0
        actor = poses[pose_index]
        actor = actor.resize((actor.width,round(actor.height*stretch)),Image.Resampling.NEAREST)
        actor = actor.rotate(tilt,Image.Resampling.NEAREST,expand=True)
        actor = actor.crop(actor.getchannel("A").getbbox())
        # Anchor just behind the shoulders, since the tail changes the sprite bounds.
        anchor = round(actor.width * (.62 if pose_index in (0,3) else .66))
        frame.paste(actor,(x-anchor,y-actor.height-bob),actor)
        if (a,b) == (50,120) and i < 5:
            frame = Image.blend(Image.new("RGB",frame.size,"#101b2a"),frame,i/5)
        if a == b == 784 and i >= count-6:
            frame = Image.blend(frame,Image.new("RGB",frame.size,"#101b2a"),
                                (i-count+7)/6)
        frames.append(frame)

args.output.parent.mkdir(parents=True, exist_ok=True)
frames[0].save(args.output, save_all=True, append_images=frames[1:],
               duration=75, loop=0, optimize=True)
print(f"![Pixel-art developer journey](./{quote(args.output.name)})")
