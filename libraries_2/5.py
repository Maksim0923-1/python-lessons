from PIL import Image, ImageDraw


def board(num, size):
    image = Image.new('RGB', (num * size, num * size), 'white')
    draw = ImageDraw.Draw(image)
    for row in range(num):
        for col in range(num):
            if (row + col) % 2 == 0:
                x = col * size
                y = row * size
                draw.rectangle((x, y, x + size - 1, y + size - 1), 'black')
    image.save('res.png')
