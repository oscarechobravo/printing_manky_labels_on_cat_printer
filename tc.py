from PIL import Image, ImageDraw, ImageFont, ImageText
import ast
from pathlib import Path
import random

IMAGE_FILE = "test.png"
#load the text file that contains your dict created at artbook.club bby
# make sure you've removed any gross non unicode characters from the source file so this will work
def load_dict(filename: str):
    with open(filename):
        your_file = Path(filename)
        your_dict = ast.literal_eval(your_file.read_text())
    return your_dict

#['this #adj# #teatowel# was #recovered# from #foundlocation# in #place#. #thoughts#. Donated: #month# #year#']
def get_tea_towel_description(dic):
    tt_str = dic.get("origin")[0]
    tt_str = tt_str.replace("#adj#", dic.get("adj")[random.randrange(len(dic.get("adj"))-1)])
    tt_str = tt_str.replace("#teatowel#", dic.get("teatowel")[random.randrange(len(dic.get("teatowel"))-1)])
    tt_str = tt_str.replace("#recovered#", dic.get("recovered")[random.randrange(len(dic.get("recovered"))-1)])
    tt_str = tt_str.replace("#foundlocation#", dic.get("foundlocation")[random.randrange(len(dic.get("foundlocation"))-1)])
    tt_str = tt_str.replace("#place#", dic.get("place")[random.randrange(len(dic.get("place"))-1)])
    tt_str = tt_str.replace("#thoughts#", dic.get("thoughts")[random.randrange(len(dic.get("thoughts"))-1)])
    tt_str = tt_str.replace("#month#", dic.get("month")[random.randrange(len(dic.get("month"))-1)])
    tt_str = tt_str.replace("#year#", dic.get("year")[random.randrange(len(dic.get("year"))-1)])
    return tt_str

def get_wrapped_text(text: str, font: ImageFont.ImageFont,
                     line_length: int):
        lines = ['']
        for word in text.split():
            line = f'{lines[-1]} {word}'.strip()
            if font.getlength(line) <= line_length:
                lines[-1] = line
            else:
                lines.append(word)
        return '\n'.join(lines)

def tt_image_create(fn):
    IMAGE_FILE = fn
    print("generating tea towel label")
    tt_count = 0 #tea towel caption count

    json_data= load_dict("artbot.club")

    text = get_tea_towel_description(json_data)
    print("String generated: ", text)
    font = ImageFont.truetype("Arial.ttf", 24)
    # text = "An example line of text that will need to be wrapped. We made it longer so you didn\'t have to. We found it behind the sofa. no one died though."
    wrapped_text = get_wrapped_text(text, font, line_length=200)
    text = ImageText.Text(wrapped_text, font)
    text.embed_color()
    #text.stroke(2, "#0f0")

    im = Image.new("L", text.get_bbox()[2:], color=255)
    d = ImageDraw.Draw(im)
    d.text((0, 0), text, font=font, fill=0)
    im.save(IMAGE_FILE)
    print("Image Saved for printing")
 
