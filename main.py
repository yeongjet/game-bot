import logging
# logging.basicConfig(filename='logs.log', level=logging.DEBUG)
logging.basicConfig(
    filename='logs.log',
    filemode='w',
    level=logging.DEBUG,
    format='%(name)s - %(levelname)s - %(message)s'

    # format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logging.getLogger('obsws_python').setLevel(logging.ERROR)
logging.getLogger('PIL').setLevel(logging.ERROR)

import sys
from affairs import shimen_task

# logging.basicConfig(level=logging.CRITICAL,  handlers=[
#         logging.FileHandler("debug.log"),
#         logging.StreamHandler()
#     ])
# logging.getLogger().addHandler(logging.StreamHandler(sys.stdout))

# logging.basicConfig(
#     level=logging.NOTSET,
#     format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
#     # handlers=[
#     #     logging.FileHandler("debug.log"),
#     #     logging.StreamHandler(sys.stdout)
#     # ]
# )

# while True:
#     shimen_task.execute()

shimen_task.execute()