import numpy as np
from . import estimateOrientation as orien
from stuff.readCsv import get_gyro_accl_data
from pathlib import Path

acc_world = orien.rotateAccel()

gyro_path = Path("..") / "map" / "data" / "gyro.csv"
accl_path = Path("..") / "map" / "data" / "accl.csv"
data, _, _ = get_gyro_accl_data(gyro_path.resolve(), accl_path.resolve())

dt = np.diff(data["cts"].to_numpy(), prepend=0)

def integrate_to_vel():
    velocity = np.zeros_like(acc_world)

    for i in range(1, len(acc_world)):
        velocity[i] = velocity[i - 1] + acc_world[i] * dt[i]
    return velocity

def integrate_to_pos():
    pos = np.zeros_like(acc_world)
    vel = integrate_to_vel()

    for i in range(1, len(acc_world)):
        pos[i] = pos[i - 1] + vel[i] * dt[i]
    return pos
