from elements.panels import ToolPanel
from utils.screen_capturer import obs
from monitor import Monitor
import time
import logging

logger = logging.getLogger(__name__)

# (<PetType.LANG: 1>, <PetAttr.CONSTITUTION: 1>)
# @logger
def execute(clues):
    pet_type, pet_attr = clues
    # TODO: 确保道具栏处于关闭状态(按下ALT+E，如果有"道具栏"则关闭)

    ToolPanel.open()
    time.sleep(1)
    Monitor.next_stage()

    # select_tool()
    return