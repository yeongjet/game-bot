import tomllib
from . import sundry

with open("config.toml", "rb") as data:
    data = tomllib.load(data)

obs = data["obs"]
serial_port = data["serial_port"]