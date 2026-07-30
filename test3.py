from zipfile import *
import json as js
from pygame import *
from re import *
def DictKV(dicte):
    for i in dicte:
        yield i, dicte[i]

def openchar(name):
    with ZipFile(f"animations/{name}.char", "r") as char:
        with char.open("r.json") as r:
            rules = js.loads(b''.join(r.readlines()))
            sprites = {}
            for i in list(filter(lambda x: match(r".+\.png", x), char.namelist())):
                sprites[i.split(".")[0]] = image.load(char.open(i))
        return rules, sprites
def assemble(rules, state, frame, sprites):
    canvas = Surface((rules["W"], rules["H"])).convert_alpha()
    canvas.fill((0,0,0,1))
    if type(rules["pos"][state]) != str:
        for key,val in DictKV(rules["pos"][state][frame]):
            canvas.blit(sprites[sub(r"(.*)\d+$",r"\1",key)], val)
    else:
        match rules["pos"][state].split(" ")[0]:
            case "flip":
                canvas = transform.flip(assemble(rules, rules["pos"][state].split(" ")[2], frame, sprites), rules["pos"][state].split(" ")[1] == "H", rules["pos"][state].split(" ")[1] == "V")
    return canvas

def asembleinfosheet(rules, state, sprites):
    return [assemble(rules, state, i, sprites) for i in range(len(rules["pos"][state]))]