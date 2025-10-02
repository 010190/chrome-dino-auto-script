from PIL import Image

for obj in ["big_cacti.png", "bird.png", "many_cactis.png", "small_cacti.png", "three_cactis.png",
                "two_cactis.png"]:
    im = Image.open(obj)
    print(im.width/2, im.height/2)