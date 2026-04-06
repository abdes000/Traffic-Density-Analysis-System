import numpy as np

traffic_data = np.array([300, 200, 500, 800, 50])
print(traffic_data)
daily_total = np.sum(traffic_data)
ranks = np.argsort(-daily_total)
print("Ranks: ", ranks)
peak = np.argmax(traffic_data)
off_peak = np.argmin(traffic_data)
print("Maximum Index: ", peak, "Value: ", traffic_data[peak])
print("minimum index: ", off_peak, "Value: ", traffic_data[off_peak])