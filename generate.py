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
cool = ImageOps.colorize(ImageOps.grayscale(background), "#627d9d",
                         "#fff6e1", mid="#c6dbed")
background = Image.blend(Image.new("RGB", cool.size, "#e8f3f7"), cool, .70)
backdrop = ImageDraw.Draw(background)
for left, right in ((0,241),(305,594),(660,899)):
    backdrop.line((left,193,right,193),fill="#537c83",width=1)
backdrop.rectangle((0,221,899,299),fill="#f4f9fa")
backdrop.line((0,221,899,221),fill="#c2d9de")
title = ImageFont.load_default(size=29)
eyebrow = ImageFont.load_default(size=11)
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
keyword, identifier, string, punctuation = "#8950a9", "#145baa", "#a52742", "#405568"
snippets = (
    (("const ",keyword),("el",identifier),(" = ",punctuation),("document.body",identifier)),
    (("class ",keyword),("App",identifier),(" {}",punctuation)),
    (("return ",keyword),("true",identifier),(";",punctuation)),
    (("querySelector",identifier),("(",punctuation),("'main'",string),(")",punctuation)),
    (("<main>",identifier),),
    (("display",identifier),(": ",punctuation),("grid",string),(";",punctuation)),
    (("new ",keyword),("App",identifier),("()",punctuation)),
)
snow = [(random.randrange(30,730), random.randrange(142), random.uniform(1.7, 3.6),
         random.choice(snippets)) for _ in range(10)]
snow_font = ImageFont.load_default(size=11)
stops = [(left, checkpoint, stage["skill"], stage["learned"])
         for (left, checkpoint), stage in zip(((25,120),(315,450),(617,784)), stages)]

def fitted_font(label, size):
    font = ImageFont.load_default(size=size)
    while font.getlength(label) > 231:
        size -= 1
        font = ImageFont.load_default(size=size)
    return font

stage_fonts = [(fitted_font(heading,17),fitted_font(subtitle,13))
               for _,_,heading,subtitle in stops]
segments = [(50,120,0,9), (120,120,0,14), (120,225,0,10),
            (225,318,65,12), (318,450,0,11), (450,450,0,16),
            (450,577,0,11), (577,675,65,12), (675,784,0,10),
            (784,784,0,22)]
frames = []

for a,b,arc,count in segments:
    for i in range(count):
        t = i / max(1,count-1)
        travel = t
        if not arc and (a,b) in ((50,120),(318,450),(675,784)):
            travel = 1-(1-t)**1.4
        elif not arc and (a,b) in ((120,225),(450,577)):
            travel = t**1.4
        x, y = round(a + (b-a)*travel), round(195 - arc*4*t*(1-t))
        frame = background.copy()
        d = ImageDraw.Draw(frame)
        for sx,sy,speed,tokens in snow:
            n = len(frames)
            px = sx + round(3*sin(n/20+sy))
            py = 72 + (sy+round(n*speed))%103
            for token, color in tokens:
                foreground = Image.blend(Image.new("RGB",(1,1),frame.getpixel((min(899,max(0,int(px))),py))),
                                         Image.new("RGB",(1,1),color), .82).getpixel((0,0))
                d.text((px,py), token, font=snow_font, fill=foreground)
                px += d.textlength(token, font=snow_font)
        d.text((29,19), "DEVELOPER JOURNEY", font=eyebrow, fill="#345665")
        d.text((28,33), name, font=title, fill="#172f49")
        current = 0 if x < 318 else 1 if x < 675 else 2
        d.text((870,29), f"0{current+1} / 03", font=eyebrow, fill="#345665",anchor="ra")
        d.line((30,233,869,233),fill="#b3cbd1")
        d.line((30,233,round(30+839*(x-50)/734),233),fill="#268575")
        for j,(left, checkpoint, heading, subtitle) in enumerate(stops):
            active = j == current
            marker = left + 5
            d.ellipse((marker-3,230,marker+3,236),
                      fill="#268575" if active else "#f4f9fa",outline="#59958e")
            d.text((marker,244), heading, font=stage_fonts[j][0],
                   fill="#14554e" if active else "#243b54")
            d.text((marker,267), subtitle, font=stage_fonts[j][1], fill="#435c70")
        if arc:
            pose_index = 2 if i == 0 else 4 if t >= .80 else 3
            tilt = round(11*sin(2*pi*t))
            stretch = .84 if pose_index == 2 else 1
            bob = 0
        elif a == b:
            pose_index, tilt, stretch, bob = 2, 0, .89 + .025*sin(i*pi/10), 0
        else:
            gait = (x % 36) / 36
            pose_index = 0 if .20 <= gait < .70 else 1
            tilt = round(2*sin(2*pi*gait))
            stretch = 1 - .05*(1+cos(2*pi*gait))/2
            if a in (318,675) and i < 3:
                pose_index = 4
                stretch = .84 + .06*i
            if b in (120,450,784) and i >= count-2:
                pose_index, tilt, stretch = 2, 0, .92
            bob = 0
        actor = poses[pose_index]
        actor = actor.resize((actor.width,round(actor.height*stretch)),Image.Resampling.NEAREST)
        actor = actor.rotate(tilt,Image.Resampling.NEAREST,expand=True)
        actor = actor.crop(actor.getchannel("A").getbbox())
        # Anchor just behind the shoulders, since the tail changes the sprite bounds.
        anchor = round(actor.width * (.62 if pose_index in (0,3) else .66))
        frame.paste(actor,(x-anchor,y-actor.height-bob),actor)
        frames.append(frame)

args.output.parent.mkdir(parents=True, exist_ok=True)
frames[0].save(args.output, save_all=True, append_images=frames[1:],
               duration=75, loop=0, optimize=True)
print(f"![Pixel-art developer journey](./{quote(args.output.name)})")
