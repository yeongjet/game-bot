from enum import Enum
from typing import Union, overload
from PIL.ImageFile import ImageFile
from PIL import Image
import logging

logger = logging.getLogger(__name__)

class ColorChannel(Enum):
    Red = 1
    Green = 2
    Blue = 3

def replace_color(image: ImageFile,
                  color_channel: ColorChannel,
                  rgb_threshold: tuple[int, int, int],
                  target_color: tuple[int, int, int]):
    width, height = image.size
    image_copied = image.copy()
    pixels = image_copied.load()
    for w in range(width):
        for h in range(height):
            if __filter(pixels[w, h], color_channel, rgb_threshold):
                pixels[w, h] = target_color
    return image_copied

@overload
def binarize(image: ImageFile, threshold: int) -> Image:
    ...

@overload
def binarize(image: ImageFile, color_channel: ColorChannel, rgb_threshold: tuple[int, int, int]) -> Image:
    ...

def binarize(image: ImageFile,
             channel_or_threshold: Union[ColorChannel, int],
             rgb_threshold: tuple[int, int, int] = None) -> Image:
    width, height = image.size
    logger.debug("binarize() - width:%s height:%s", width, height)
    image_copied = image.copy()
    pixels = image_copied.load()
    for w in range(width):
        for h in range(height):
            if __filter(pixels[w, h], channel_or_threshold, rgb_threshold):
                pixels[w, h] = (255, 255, 255)
            else:
                pixels[w, h] = (0, 0, 0)
    return image_copied

@overload
def split_h_by_threshold(image: ImageFile, threshold: int) -> list[tuple[int, ImageFile]]:
    ...

@overload
def split_h_by_threshold(image: ImageFile, color_channel: ColorChannel, rgb_threshold: tuple[int, int, int]) -> list[tuple[int, ImageFile]]:
    ...

def split_h_by_threshold(image: ImageFile,
            channel_or_threshold: Union[ColorChannel, int],
            rgb_threshold: tuple[int, int, int] = None
            ) -> list[tuple[int, ImageFile]]:
    binarize = True
    image_copied = image.copy()
    width, height = image.size
    # 文字投影到y坐标
    y_flags = [0] * height
    pixels = image_copied.load()
    for w in range(width):
        for h in range(height):
            if __filter(pixels[w, h], channel_or_threshold, rgb_threshold):
                y_flags[h] = 1
                if binarize:
                    pixels[w, h] = (255, 255, 255)
            else:
                if binarize:
                    pixels[w, h] = (0, 0, 0)
    # 填充小间隙
    min_gap = 20
    last_index = -1
    for i in range(len(y_flags)):
        if y_flags[i] == 1:
            if last_index != -1 and (i - last_index - 1) <= min_gap:
                for j in range(last_index + 1, i):
                    y_flags[j] = 1
            last_index = i
    result = []
    for row in __parse_h_flags(y_flags):
        result.append((row[0], crop(image_copied, (0, row[0], width, row[1]))))
    return result

def split_h_by_font_height(image: ImageFile, font_height: int):
    width, height = image.size
    num_rows = (height // font_height) + 1
    row_images = []
    for i in range(num_rows):
        row_top = i * font_height
        row_image = image.crop((0, row_top, width, row_top + font_height))
        row_images.append(row_image)
    return row_images

def joint_h(images: list[ImageFile]) -> Image:
    if not images:
        return None
    total_width = sum(img.size[0] for img in images)
    max_height = max(img.size[1] for img in images)
    joint_image = Image.new('RGB', (total_width, max_height), (255, 255, 255))
    current_x = 0
    for img in images:
        joint_image.paste(img, (current_x, 0))
        current_x += img.size[0]
    return joint_image

def crop(image: ImageFile, frame: tuple[float, float, float, float]):
    left, top, width, height = frame
    return image.crop((left, top, left + width, top + height))

def test_height(image: ImageFile) -> bool:
    image_copied = image.copy()
    _, height = image_copied.size
    pixels = image_copied.load()
    flag = True
    for h in range(height):
        if flag:
            pixels[0, h] = (255, 255, 255)
        else:
            pixels[0, h] = (0, 0, 0)
        flag = not flag
    return image_copied

# def split(image, height):
#     width = image.width
#     total_height = image.height
#     first = image.crop((0, 0, width, height))
#     second = image.crop((0, height, width, total_height))
#     return first, second

@overload
def __filter(rgb: tuple[int, int, int], threshold: int) -> bool:
    ...

@overload
def __filter(rgb: tuple[int, int, int], color_channel: ColorChannel, rgb_threshold: tuple[int, int, int]) -> bool:
    ...

def __filter(rgb: tuple[int, int, int], 
                   channel_or_threshold: Union[ColorChannel, int], 
                   rgb_threshold: tuple[int, int, int] = None) -> bool:
    r, g, b = rgb
    
    if isinstance(channel_or_threshold, int):
        # 单一阈值版本
        threshold = channel_or_threshold
        return r > threshold and g > threshold and b > threshold
    else:
        # 颜色通道版本
        color_channel = channel_or_threshold
        rt, gt, bt = rgb_threshold
        if color_channel == ColorChannel.Red:
            return r > rt and g < gt and b < bt
        elif color_channel == ColorChannel.Green:
            return r < rt and g > gt and b < bt
        elif color_channel == ColorChannel.Blue:
            return r < rt and g < gt and b > bt
        return False

def __parse_h_flags(h_flags: list[int]) -> list[tuple[int, int]]:
    result = []
    start = -1
    length = 0
    for i in range(len(h_flags)):
        if h_flags[i] == 1:
            if start == -1:
                start = i
            length += 1
        elif start != -1:
            result.append([start, length])
            start = -1
            length = 0
            
    # 处理最后一段连续1的情况
    if start != -1:
        result.append((start, length))
    return result
