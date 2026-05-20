from PIL import Image, ImageChops
import os


def trim(im):
    bg = Image.new(im.mode, im.size, im.getpixel((0, 0)))
    diff = ImageChops.difference(im, bg)
    diff = ImageChops.add(diff, diff, 2.0, -100)
    # Bounding box given as a 4-tuple defining the left, upper, right, and lower pixel coordinates.
    # If the image is completely empty, this method returns None.
    bbox = diff.getbbox()
    if bbox:
        return im.crop(bbox)


folder = '/Users/nicholasobiso/Desktop/Box 60 - Joe O/'

os.chdir(folder)

for j in os.listdir():
    if j == '.DS_Store':
        pass
    else:
        os.chdir(folder + j)
    for i in os.listdir():
        if i.endswith('.JPG'):
            bg = Image.open(i)  # The image to be cropped
            new_im = trim(bg)
            new_im.save('cropped ' + i)

            image = Image.open('cropped ' + i)

            right = 80
            left = 80
            top = 80
            bottom = 80

            width, height = image.size

            new_width = width + right + left
            new_height = height + top + bottom

            result = Image.new(image.mode, (new_width, new_height), (255, 255, 255))

            result.paste(image, (left, top))

            result.save('cropped ' + i)
