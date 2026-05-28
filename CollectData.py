import time
from datetime import datetime
import csv
import os
import airsim

class CollectData:
    def __init__(self, drone_state):
       self.drone_state = drone_state

    def every_second(self):
        dt_string = datetime.now().strftime("%Y%m%d_%H%M%S")
        timer_client = airsim.MultirotorClient()
        timer_client.confirmConnection()
        timer_client.enableApiControl(True, self.drone_state.vehicle_name)

        csv_path = os.path.join(os.path.dirname(__file__), f"survey_log_{dt_string}.csv")
        with open(csv_path, mode='w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow([
                "timestamp",
                "lin_accel_x", "lin_accel_y", "lin_accel_z",
                "ang_vel_x",  "ang_vel_y",  "ang_vel_z",
                "gps_lat", "gps_lon", "gps_alt",
                "distance"
            ])

            while self.drone_state.is_active():
                try:
                    imu = timer_client.getImuData()
                    gps = timer_client.getGpsData()
                    distance = timer_client.getDistanceSensorData(self.drone_state.sensor_name, self.drone_state.vehicle_name)
                    writer.writerow([
                        datetime.now(),
                        imu.linear_acceleration.x_val,        
                        imu.linear_acceleration.y_val,
                        imu.linear_acceleration.z_val,
                        imu.angular_velocity.x_val,           
                        imu.angular_velocity.y_val,
                        imu.angular_velocity.z_val,
                        gps.gnss.geo_point.latitude,     
                        gps.gnss.geo_point.longitude,
                        gps.gnss.geo_point.altitude,
                        distance.distance,
                        ])
                except Exception as e :
                    print(f"ERROR: {e}")
                time.sleep(1)





