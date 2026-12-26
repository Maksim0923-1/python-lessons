from PIL import Image, ImageDraw


def picture(file_name, width, height, sky_color=(117, 187, 253),
            snow_color=(255, 250, 250), trunk_color=(164, 90, 82),
            needls_color=(1, 121, 111), sun_color=(255, 219, 0)):
    image = Image.new('RGB', (width, height), sky_color)
    draw = ImageDraw.Draw(image)
    x = width // 100
    y = height // 100

    draw.rectangle((0, 80*y, width, height), snow_color)
    draw.ellipse((80*x, -20*y, 120*x, 20*y), sun_color)
    draw.rectangle((45*x, 70*y, 55*x, 90*y), trunk_color)
    draw.polygon([(50*x, 10*y), (40*x, 30*y), (60*x, 30*y)], needls_color)
    draw.polygon([(45*x, 30*y), (55*x, 30*y), (65*x, 50*y), (35*x, 50*y)], needls_color)
    draw.polygon([(40*x, 50*y), (60*x, 50*y), (70*x, 70*y), (30*x, 70*y)], needls_color)
    image.save(file_name)
