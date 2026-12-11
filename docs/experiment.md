# Experiment notes

The [saved-data comparison](../README.md#check-the-result-without-ros-or-gazebo) was checked separately from the simulation. These are the original experiment’s build and launch requirements. A fresh simulation and Ceres build have not been verified here.

## ROS 2 and Gazebo

The course environment used ROS 2 Jazzy, Gazebo Harmonic (Sim 8.7), the ROS–Gazebo bridge, a graphical Linux desktop and Python 3. The package manifests do not declare every dependency. The launch uses `ros_gz_sim`, `ros_gz_bridge`, `cv_bridge`, `teleop_twist_keyboard` and GNOME Terminal. Python dependencies include NumPy, SciPy, Matplotlib and OpenCV with ArUco. The detector uses the older `DetectorParameters.create()` API. The planning exercises also use Shapely and CVXPY.

Place this checkout under the workspace’s `src/` directory. From the workspace root in Bash, build both ROS packages and launch from a fresh directory so new recordings cannot overwrite the saved data.

```bash
source /opt/ros/jazzy/setup.bash
colcon build --packages-select applied_robotics_utilities applied_robotics
source install/setup.bash
run_dir="$(mktemp -d)" && cd "$run_dir" && ros2 launch applied_robotics assignment_8.launch.py
```

The [launch file](../applied_robotics/launch/assignment_8.launch.py) starts Gazebo, the bridge, keyboard teleoperation, odometry, filtering, landmark detection, logging and plotting. The [configuration](../applied_robotics/config/node_config.yaml) sets the initial position and sensor topics. The logger writes `pose_graph_log.txt`, `ground_truth_poses.txt` and `laserscans.txt` relative to its working directory.

## Ceres solver

The [standalone solver](../offline_graph_optimizer/graph_slam_solver.cpp) requires CMake, C++17 and Ceres with sparse linear algebra support. It is separate from the ROS build. The program writes to `../data/graph_slam_result.txt` relative to its **working directory**. Run from a temporary build directory to keep the reference results intact.

From the repository root in Bash, the following commands use the saved input and write a new result under a temporary directory.

```bash
(
  set -eu
  solver="$PWD/offline_graph_optimizer"
  work="$(mktemp -d)"
  mkdir "$work/data"
  cmake -S "$solver" -B "$work/build" -DCMAKE_CXX_STANDARD=17
  cmake --build "$work/build"
  cd "$work/build"
  ./graph_slam_solver "$solver/data/pose_graph_log.txt"
  test -s ../data/graph_slam_result.txt
  echo "$work/data/graph_slam_result.txt"
)
```

Inspect the Ceres termination report and pose count before comparing a new result. The original solver has limited input and output validation. Use the provided log format. The experimental NLopt implementation and incomplete LiDAR landmark detector are outside this workflow.
