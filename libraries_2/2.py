from PIL import Image

image = Image.open('p_23_01.jpg').convert('RGB')
width, height = image.size
r = g = b = 0
for x in range(width):
    for y in range(height):
        red, green, blue = image.getpixel((x, y))
        r += red
        g += green
        b += blue

count = width * height
print(r // count, g // count, b // count)
