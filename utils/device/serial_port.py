import sys
import serial
from utils import config
import logging

logger = logging.getLogger(__name__)

class SerialPort:
    port = None

    def __new__(cls, port, baud_rate):
        cls.port = serial.Serial(port, baud_rate)

    @classmethod
    def send(cls, data):
        cls.port.write(data)

port = config.serial_port.get('port')
baud_rate = config.serial_port.get('baud_rate')

try:
    SerialPort(port, baud_rate)
except Exception as e:
    logger.error(f"Unexpected error while connecting to serial port: {str(e)}")
    sys.exit()