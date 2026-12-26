from PIL import Image, ImageDraw


def gradient(color):
    image = Image.new('RGB', (512, 200))
    draw = ImageDraw.Draw(image)
    channel = 'RGB'.index(color.upper())
    rgb = [0, 0, 0]
    for i in range(256):
        rgb[channel] = i
        draw.rectangle((2*i, 0, 2*i + 1, 199), tuple(rgb))
    image.save('res.png')
