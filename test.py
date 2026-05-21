
import mmap
import numpy as np
import cv2
import ctypes


# 共享内存参数
SHM_NAME = "game capturer"
WIDTH = 3840  # 根据你的实际分辨率修改
HEIGHT = 2160
CHANNELS = 3
BUFFER_SIZE = WIDTH * HEIGHT * CHANNELS


FILE_MAP_READ = 0x0004  # 替代 win32con.FILE_MAP_READ
# 用ctypes调用OpenFileMappingA
kernel32 = ctypes.windll.kernel32
OpenFileMapping = kernel32.OpenFileMappingA
OpenFileMapping.restype = ctypes.c_void_p
OpenFileMapping.argtypes = [ctypes.c_uint32, ctypes.c_int, ctypes.c_char_p]

mapfile = OpenFileMapping(FILE_MAP_READ, 0, SHM_NAME.encode('utf-8'))
if not mapfile:
    raise RuntimeError("无法打开共享内存")

mm = mmap.mmap(-1, BUFFER_SIZE, tagname=SHM_NAME, access=mmap.ACCESS_READ)

while True:
    mm.seek(0)
    data = mm.read(BUFFER_SIZE)
    img = np.frombuffer(data, dtype=np.uint8).reshape((HEIGHT, WIDTH, CHANNELS))
    cv2.imshow('game capturer', img)
    if cv2.waitKey(1) & 0xFF == 27:  # ESC退出
        break

mm.close()
kernel32.CloseHandle(ctypes.c_void_p(mapfile))
cv2.destroyAllWindows()
