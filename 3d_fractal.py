from PIL import Image
import math
import random

SIZE=(512,512)
Z_SIZE=2048

def calc(x,y,z):
    shift_x = z * 0.3
    shift_y = z * 0.2
    shift_z = z * 0.1

    color_r = int((x + shift_x) % 256)
    color_g = int((y + shift_y) % 256)
    color_b = int((x * y + shift_z) % 256)

    sparkle_factor = min(z / 50.0, 1.0)
    sparkle_value = int((x % 10 + y % 15 + z % 20) % 256)

    final_r = int((color_r + sparkle_value * sparkle_factor) % 256)
    final_g = int((color_g + sparkle_value * sparkle_factor) % 256)
    final_b = int((color_b + sparkle_value * sparkle_factor) % 256)

    return (final_r, final_g, final_b)

for z in range(1, Z_SIZE + 1):
    print(f"{z/Z_SIZE*100}%")
    img=Image.new('RGB',SIZE)
    pixels=img.load()
    for x in range(1,SIZE[0]+1):
        for y in range(1,SIZE[1]+1):
            pixels[x-1,y-1]=calc(x,y,z)
    img.save(f'images\\{z}.png')
