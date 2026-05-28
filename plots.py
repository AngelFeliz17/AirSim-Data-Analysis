import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime
import os

import glob

airsim_base_path = r"C:\Users\Angel\OneDrive\Documents\AirSim"

latest_airsim_folder = max(
    glob.glob(os.path.join(airsim_base_path, "*")),
    key=os.path.getmtime
)

trajectory_file_path = os.path.join(
    latest_airsim_folder,
    "airsim_rec.txt"
)

# trajectory_file_path = r"C:\Users\Angel\OneDrive\Documents\AirSim\2026-05-25-22-13-30\airsim_rec.txt"
# sensors_file_path = r"C:\Users\Angel\Colosseum\PythonClient\multirotor\analytics\survey_log_20260525_221333.csv"

sensor_logs_path = r"C:\Users\Angel\Colosseum\PythonClient\multirotor\analytics"

sensors_file_path = max(
    glob.glob(os.path.join(sensor_logs_path, "survey_log_*.csv")),
    key=os.path.getmtime
)

figures_path = r"C:\Users\Angel\Colosseum\PythonClient\multirotor\analytics\figures"

def trajectory_plot():
    dt_string = datetime.now().strftime("%Y%m%d_%H%M%S")
    os.makedirs(os.path.join(figures_path, 'trajectories'), exist_ok=True)
    trajectory_path = os.path.join(figures_path, 'trajectories', f'trajectory_{dt_string}.png')

    df = pd.read_csv(trajectory_file_path, sep='\t')

    x = df['POS_X']
    y = df['POS_Y']

    plt.figure(figsize=(8, 6))
    plt.plot(x, y, label='Drone Path')

    # Mark start point
    plt.scatter(x.iloc[0], y.iloc[0], s=100, label='Start')
    plt.text(x.iloc[0], y.iloc[0], 'Start')

    # Mark end point
    plt.scatter(x.iloc[-1], y.iloc[-1], s=100, label='End')
    plt.text(x.iloc[-1], y.iloc[-1], 'End')

    plt.xlabel('X Position')
    plt.ylabel('Y Position')
    plt.title('Drone Trajectory')
    plt.legend()
    plt.grid(True)
    plt.axis('equal')

    plt.savefig(trajectory_path)
    plt.show()
    plt.close()

def sensor_plots():
    dt_string = datetime.now().strftime("%Y%m%d_%H%M%S")
    df = pd.read_csv(sensors_file_path)
    os.makedirs(os.path.join(figures_path, 'sensors'), exist_ok=True)

    linear_path = os.path.join(figures_path, 'sensors', f'linear_{dt_string}.png')
    angular_path = os.path.join(figures_path, 'sensors', f'angular_{dt_string}.png')
    gps_path = os.path.join(figures_path, 'sensors', f'gps_{dt_string}.png')
    distance_path = os.path.join(figures_path, 'sensors', f'distance_{dt_string}.png')

    # Linear Acceleration Plot
    plt.figure(figsize=(8, 6))
    plt.plot(df['lin_accel_x'], label = "Accel X")
    plt.plot(df['lin_accel_y'], label = "Accel Y")
    plt.plot(df['lin_accel_z'], label = "Accel Z")

    plt.xlabel('Sample')
    plt.ylabel('Acceleration')
    plt.title('Linear Acceleration')

    plt.legend()
    plt.grid(True)
    plt.savefig(linear_path)
    plt.show()
    plt.close()

    # Angular Velocity Plot
    plt.figure(figsize=(8, 6))
    plt.plot(df['ang_vel_x'], label = "Angular Vel X")
    plt.plot(df['ang_vel_y'], label = "Angular Vel Y")
    plt.plot(df['ang_vel_z'], label = "Angular Vel Z")

    plt.xlabel('Sample')
    plt.ylabel('Angular Velocity')
    plt.title('Angular Velocity')

    plt.legend()
    plt.grid(True)

    plt.savefig(angular_path)
    plt.show()
    plt.close()

    # GPS Sensor
    plt.figure(figsize=(8, 6))

    plt.plot(df['gps_lat'], label="Latitude")
    plt.plot(df['gps_lon'], label="Longitude")
    plt.plot(df['gps_alt'], label="Altitude")

    plt.title("GPS Sensor")
    plt.legend()
    plt.grid(True)

    plt.savefig(gps_path)
    plt.show()
    plt.close()

    # Distance From Objects Plot
    plt.figure(figsize=(8, 6))

    plt.plot(df['distance'], label='Distance')

    plt.xlabel('Sample')
    plt.ylabel('Distance (m)')
    plt.title('Distance Sensor')

    plt.legend()
    plt.grid(True)

    plt.savefig(distance_path)
    plt.show()
    plt.close()

if __name__ == "__main__":
    sensor_plots()
    trajectory_plot()