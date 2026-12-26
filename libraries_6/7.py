import numpy as np
from PIL import Image


def bw_convert():
    image = Image.open('image.jpg').convert('RGB')
    pixels = np.array(image)
    gray = np.round(pixels @ [0.2989, 0.5870, 0.1140]).astype(np.uint8)
    result = np.stack((gray, gray, gray), axis=2)
    Image.fromarray(result).save('res.jpg')
