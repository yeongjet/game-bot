import re
import sys
import base64
from io import BytesIO
from PIL import Image
import obsws_python
from utils import config
from PIL.ImageFile import ImageFile
import logging

logger = logging.getLogger(__name__)

class Obs:
    obs_client = None
    scene_item = None

    def __new__(cls, password, scene_name, host='localhost', port=4455):
        obs_client = obsws_python.ReqClient(host = host, port = port, password = password, timeout = 3)
        cls.obs_client = obs_client
        cls.scene_item = obs_client.get_scene_item_list(scene_name).scene_items[0]

    @classmethod
    def screenshot(cls, width=2880, height=2160, quality=100) -> ImageFile:
        screenshot = cls.obs_client.get_source_screenshot(
            name=cls.scene_item['sourceName'],
            width=cls.scene_item['sceneItemTransform']['sourceWidth'],
            height=cls.scene_item['sceneItemTransform']['sourceHeight'],
            img_format='png',
            quality=quality
        )
        image_base64 = re.sub('^data:image/.+;base64,', '', screenshot.image_data)
        image = Image.open(BytesIO(base64.b64decode(image_base64))).convert("RGB")
        image = cls._crop_center(image, width, height)
        return image

    @classmethod
    def _crop_center(cls, image, crop_width, crop_height):
        img_width, img_height = image.size
        left = (img_width - crop_width) // 2
        top = (img_height - crop_height) // 2
        right = (img_width + crop_width) // 2
        bottom = (img_height + crop_height) // 2
        return image.crop((left, top, right, bottom))

password = config.obs.get('password')
scene_name = config.obs.get('scene_name')

try:
    Obs(password, scene_name)
except Exception as e:
    logger.error(f"Unexpected error while connecting to OBS: {str(e)}")
    sys.exit()