# Applied Robotics · From ROS 2 topics to graph SLAM

**Erik LaBrot · University of West Florida · CAP 6990 · Spring 2025**

I built a simulated robot that could plan around obstacles, estimate its motion from LiDAR and an IMU, and use camera observations to correct its estimated path after a drive. Each [course milestone](coursework/README.md) builds toward the final Gazebo experiment.

## How much drift could the robot correct?

On one saved drive, the extended Kalman filter (EKF) estimated the robot’s position with **1.029 m** of root mean square error. After offline graph optimization, the error was **0.232 m** across the same 540 poses, a **77.5% reduction**.

![The orange EKF trajectory drifts away from Gazebo ground truth. The optimized trajectory tracks it more closely, although error grows toward the end.](docs/trajectory.png)

The largest visible correction is along the lower straightaway. Near the end of the run, the optimized position still differs from ground truth by about half a meter. A useful follow-up would be to compare error with the number and geometry of visible landmarks on repeated drives.

### Check the result without ROS or Gazebo

From the repository root, use Python 3 with NumPy and Matplotlib installed. The [original plotter](offline_graph_optimizer/data/graph_slam_plotter.py) reads the committed files and draws the trajectories. Its formatting differs from the figure above.

```sh
cd offline_graph_optimizer/data
python3 graph_slam_plotter.py
```

Expected output for the saved data

```text
RMSE (EKF vs Ground Truth): 1.0287
RMSE (SLAM vs Ground Truth): 0.2315
```

This comparison uses 2D Euclidean position error in meters. The [logger](applied_robotics/applied_robotics/pose_graph_collection.py) saves the latest Gazebo ground truth at each EKF callback. The plotter compares poses in recording order, without independent timestamp synchronization. Both estimates come from one simulation. The offline solver can use observations from later in the drive.

## Follow the data

1. **LiDAR odometry.** [Iterative closest point](applied_robotics/applied_robotics/icp.py) registers successive scans. The [odometry node](applied_robotics/applied_robotics/icp_node.py) accumulates the transforms.
2. **State estimation.** The [EKF node](applied_robotics/applied_robotics/ekf_node.py) predicts motion from the simulated IMU and updates the estimate with LiDAR odometry.
3. **Landmarks.** The [camera node](applied_robotics/applied_robotics/aruco_detector.py) uses OpenCV’s solvePnP to locate an ArUco marker, then offsets the marker pose to estimate the cube center in the robot frame.
4. **Offline optimization.** The [C++ solver](offline_graph_optimizer/graph_slam_solver.cpp) uses Ceres to fit poses and landmark positions using relative observations and a command-based motion model. The [saved results](offline_graph_optimizer/data/graph_slam_result.txt) contain 540 poses and nine landmarks.

[Course history](coursework/README.md) · [Build and experiment notes](docs/experiment.md) · [ROS messages and actions](applied_robotics_utilities)

The original course code includes AI-assisted work. The source headers credit ChatGPT (GPT-4o) for much of the C++ solver and scan plotter, and parts of the experimental Python optimizer.
