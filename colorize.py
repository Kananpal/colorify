from PIL import Image, ImageEnhance
import os

def colorize_image(input_path, output_path):

    img = Image.open(input_path)
    img = img.convert("RGB")

    enhancer = ImageEnhance.Color(img)
    img = enhancer.enhance(2.5)

    enhancer2 = ImageEnhance.Brightness(img)
    img = enhancer2.enhance(1.1)

    img.save(output_path)

    return output_path