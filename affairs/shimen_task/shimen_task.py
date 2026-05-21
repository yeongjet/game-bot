from definitions import ShiMenTaskType
from . import capture_pet
from monitor import Monitor
import logging
# (3, <TaskType.SHI_MEN: 1>, <ShiMenTaskType.CAPTURE_PET: 1>, (<PetType.LANG: 1>, <ShiMenTaskCapturePetAttr.CONSTITUTION: 1>)
def execute():
    logging.info('executing shimen task')
    Monitor().next_stage()
    shimen_task_info = Monitor().shimen_task
    if not shimen_task_info:
        logging.warning('shimen task not found')
        return
    times, task_type, clues, _content = shimen_task_info
    if task_type == ShiMenTaskType.CAPTURE_PET:
        capture_pet.execute(clues)
