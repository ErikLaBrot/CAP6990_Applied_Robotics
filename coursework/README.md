# Course history

The [final project](../README.md) stays at the repository root. This directory preserves early submissions as they were found. Its `COLCON_IGNORE` marker keeps the archived packages out of the final build. Later assignments share one codebase, with Git tags marking the original snapshots.

| Assignment | What changed | Original revision |
| --- | --- | --- |
| [1 · Topics and filtering](assignment_1/) | Publish random values and use a rolling average to smooth them. | `073e66c` |
| [2 · Motion actions](assignment_2/) | Early action server and controller outline. The client is empty and the server has unfinished method bodies. This snapshot cannot run. | `073e66c` |
| 3 · Unverified | No independent submission recovered. See the controller notes below. | Unknown |
| [4 · Planning and perception](assignment_4/) | Detect ArUco cubes, plan with a rapidly exploring random tree and replan when a new obstacle appears. | `26a38e8` |
| [5 · Path smoothing](../applied_robotics/applied_robotics/ces_optimizer.py) | Smooth the planner’s output with convex elastic smoothing. | `89af566` |
| [6 · LiDAR odometry](../applied_robotics/applied_robotics/icp.py) | Register consecutive scans with ICP and compare the estimated path with ground truth. | `aa2557b` |
| [7 · Sensor fusion](../applied_robotics/applied_robotics/extended_kalman_filter.py) | Fuse IMU and LiDAR measurements with an EKF and improve scan correspondence search. | `7145f1e` |
| [8 · Offline graph SLAM](../offline_graph_optimizer/) | Use landmark observations and a motion model to optimize the trajectory and compare it with ground truth. | `d709d8a` |

## What survived between Assignments 2 and 4?

The [Assignment 2 outline](assignment_2/assignment_2/move_server.py) calls for a position controller. Assignment 4 contains a [PID controller](assignment_4/assignment_4/assignment_4/pid_controller.py) and a [position controller](assignment_4/assignment_4/assignment_4/position_controller.py) dated February 11, 2025. Its planner, movement server and camera detector are dated February 22. The earlier controllers may come from the intervening exercise, but their headers say Assignment 4.

The [original instructions](assignment_4/readme.md) mention a folder named `assignment3`. Assignment 5 repeats that instruction even though its package names changed. The folder name alone cannot establish what Assignment 3 contained.

## Inspect a milestone

Assignments 1 and 2 share a single source commit. Assignment 4 has its own snapshot and a [later port](https://github.com/ErikCLabrot/CAP6990_Applied_Robotics/commit/c2a568a370cb20950ce8dca4e5541a131f50d92e) into the shared project. Links for 5–8 open the final versions of the relevant files. To read the original version without switching branches, use the matching tag or revision.

```sh
git tag --list 'coursework/*'
git show coursework/assignment-6:README.md
git show 7145f1e:applied_robotics/applied_robotics/ekf_node.py
```

Original instructions inside the snapshots refer to submission ZIPs, older package names and earlier dependencies. Use the [experiment notes](../docs/experiment.md) for the final project.
