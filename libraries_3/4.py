from PIL import Image, ImageFilter


def motion_blur(n):
    image = Image.open('image.jpg')
    image = image.rotate(270, expand=True)
    image = image.filter(ImageFilter.GaussianBlur(n))
    image.save('res.jpg')
