from PIL import Image, ImageDraw


def picture(file_name, width, height, sky_color=(135, 206, 235),
            ocean_color=(1, 123, 146), boat_color=(135, 69, 53),
            sail_color=(255, 255, 255), sun_color=(255, 207, 64)):
    image = Image.new('RGB', (width, height), sky_color)
    draw = ImageDraw.Draw(image)
    x = width // 100
    y = height // 100

    draw.rectangle((0, 80*y, width, height), ocean_color)
    draw.ellipse((80*x, -20*y, 120*x, 20*y), sun_color)
    draw.polygon([(25*x, 65*y), (75*x, 65*y), (70*x, 85*y), (30*x, 85*y)], boat_color)
    draw.rectangle((49*x, 30*y, 51*x, 65*y), boat_color)
    draw.polygon([(51*x, 30*y), (66*x, 45*y), (51*x, 60*y)], sail_color)
    image.save(file_name)
