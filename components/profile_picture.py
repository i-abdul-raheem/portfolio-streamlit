from PIL import Image, ImageDraw, ImageOps


def profile_picture(col):
    size = 800

    img = Image.open("images/my_pic.jpeg").convert("RGBA")

    img = ImageOps.fit(img, (size, size), centering=(0.5, 0.2))

    mask = Image.new("L", img.size, 0)
    draw = ImageDraw.Draw(mask)
    draw.ellipse((0, 0, size - 1, size - 1), fill=255)

    img.putalpha(mask)

    return col.image(img, width="stretch")
