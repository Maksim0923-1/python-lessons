from PIL import Image


def transparency(filename1, filename2):
    first = Image.open(filename1).convert('RGB')
    second = Image.open(filename2).convert('RGB')
    result = Image.blend(first, second, 0.5)
    result.save('res.jpg')
