from PIL import Image


def twist_image(input_file_name, output_file_name):
    image = Image.open(input_file_name)
    w, h = image.size
    mid = w // 2
    left = image.crop((0, 0, mid, h))
    right = image.crop((w - mid, 0, w, h))
    image.paste(right, (0, 0))
    image.paste(left, (w - mid, 0))
    image.save(output_file_name)
