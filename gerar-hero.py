from PIL import Image

im = Image.open("public/loja/supercarros.jpg").convert("RGB")
im.thumbnail((2200, 2200))
im.save("public/loja/hero.jpg", quality=80, optimize=True, progressive=True)