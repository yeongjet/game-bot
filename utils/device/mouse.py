from . serial_port import SerialPort

# 帧头 头标志 命令码 数据包
# 1B   1B    1B     6B
# 0x57 0x02  0x22   data

# 数据包
# 鼠标按键  offset_x_l  offset_x_h   offset_y_l  offset_y_h  key_codes
# 1B       1B          1B           1B          1B          1B
# 
# 第 2 和 3 字节：光标在 X 方向（横坐标，左右方向）的移动距离；
# 数值=字节 3*256+字节 2；
# 数值<32768；向右移动，移动像素点=数值；
# 数值>=32768；向左移动，移动像素点=65536-数值
# 
# 光标在 Y 方向（纵坐标，上下方向）的移动距离；
# 数值=字节 5*256+字节 4；
# 数值<32768；向下移动，移动像素点=数值

L_KEY = 0x01
R_KEY = 0x02
M_KEY = 0x04

# 随机延时 (最小值，最大值)（单位：毫秒）
delay = (20,100)

class Mouse:
    def __init__(self):
        self.coord = None

    def set_coord(self, coord: tuple[int, int]):
        self.coord = coord

    def move_to(self, coord: tuple[int, int]):
        byte5, byte4, byte3, byte2 = 0, 0, 0, 0
        offset = coord[0] - self.coord[0], coord[1] - self.coord[1]
        if offset[0] >= 0:
            byte3 = offset[0] >> 8
            byte2 = offset[0] & 255
        else:
            byte3 = (65536 - offset[0]) >> 8
            byte2 = (65536 - offset[0]) & 255
        if offset[1] >= 0:
            byte5 = offset[1] >> 8
            byte4 = offset[1] & 255
        else:
            byte5 = (65536 - offset[0]) >> 8
            byte4 = (65536 - offset[0]) & 255
        data = [0x57, 0x02, 0x22, 0x00, byte2, byte3, byte4, byte5, 0x00]
        SerialPort.send(data)

    def __click(key_code: int):
        data = [0x57, 0x02, 0x32, delay[0], delay[1], key_code]
        SerialPort.send(data)

    def right_click(self):
        self.__click(R_KEY)

mouse = Mouse()