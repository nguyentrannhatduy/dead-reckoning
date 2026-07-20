import pandas as pd

def get_gyro_accl_data(gyropath, acclpath):
	gyro = pd.read_csv(gyropath)
	accl= pd.read_csv(acclpath)

	gyro = gyro.rename(columns={
		"Gyroscope [rad/s]": "gyro_x",
		"1": "gyro_y",
		"2": "gyro_z",
		"temperature [°C]": "temp"
		})
	accl = accl.rename(columns={
		"Accelerometer [m/sÂ²]": "accl_x",
		"1": "accl_y",
		"2": "accl_z",
		"temperature [Â°C]": "temp"
		})

	gyro["cts"] = gyro["cts"].round(3)
	accl["cts"] = accl["cts"].round(3)

	data = pd.merge_asof(accl, gyro, on="cts")
	data = data.drop(columns=["date_y","temp_y"])
	data = data.rename(columns={
		"date_x": "date",
		"temp_x": "temp"
		})

	gyro_data = data[["gyro_x","gyro_y","gyro_z"]]
	accl_data = data[["accl_x","accl_y","accl_z"]]
	return data, gyro_data.to_numpy(), accl_data.to_numpy()
