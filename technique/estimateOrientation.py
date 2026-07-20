from ahrs.filters import Madgwick 
from stuff.readCsv import get_gyro_accl_data
import numpy as np
import quaternionic
from pathlib import Path

gyro_path = Path("..") / "map" / "data" / "gyro.csv"
accl_path = Path("..") / "map" / "data" / "accl.csv"
_, gyro, accl = get_gyro_accl_data(gyro_path.resolve(), accl_path.resolve())

def Get_quaternions():
    q = np.array([1.0,0.0,0.0,0.0])
    quaternions = []
    madgwick = Madgwick()

    for i in range (len(gyro)):
        q = madgwick.updateIMU(q=q, gyr=gyro[i], acc=accl[i])
        quaternions.append(q)
    return np.array(quaternions)

def rotateAccel():
	acc_world = []
	quaternions = Get_quaternions()

	for q, a in zip(quaternions, accl):
		quat = quaternionic.array(q)

		rotatedBody = quat.rotate(a)
		acc_world.append(rotatedBody)

	acc_world = np.array(acc_world)
	acc_world[:,2] -= 9.81#remove gravity
	return acc_world
