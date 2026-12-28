# Articulated Robotics videos 6-9 step sheet QA — Agent 15 (#80)
Signed Agent 15, 2026-12-27 (Cairo). Static only, sim HOLD, no ROS run/installs. Nanolize BLOCKED/not installed (exact blocker: pending owner go-ahead).
Source note: tutorial = Articulated Robotics (Josh Newans) ROS2 series; exact video titles/order not verified live in this pass — marked deviation, do not treat numbering as canonical until Barry confirms playlist revision.

## Video 6 — Gazebo simulation setup (deviation: title unverified)
Steps QA: spawn robot in Gazebo, gz_ros2_control plugin, joint_state_broadcaster. Applied to Delta: BLOCKED by sim HOLD; Delta uses gz Vector3d bridge not ros2_control diff-drive. Deviation: Delta cap 1.40 N·m, geometry Rb74.65/Rp34.7/L1 129.9/L2 315.7.
## Video 7 — ros2_control / controllers (deviation: title unverified)
Steps QA: controller_manager, YAML controllers, hardware interface plugin. Applied: Delta controllers.yaml exists ros2/delta_description/config/; hardware interface TODO, no joint feedback — REPAIR.
## Video 8 — Differential drive / teleop (deviation: title unverified)
Steps QA: diff_drive_controller, cmd_vel. Applied: Delta is parallel arm + belt track_cmd_vel [-1,1] m/s, not diff-drive — deviation marked, do not copy.
## Video 9 — Sensors / camera-lidar (deviation: title unverified)
Steps QA: sensor plugins, bridges. Applied: Delta cameras unbridged (audit #1607) — REPAIR.

## Tools research (GitHub maintained, Jazzy, free)
| Tool | Use | Jazzy | Cost |
|---|---|---|---|
| ros2_control / gz_ros2_control | controllers/hardware | yes | free |
| ros_gz_bridge | gz<->ROS topics | yes | free |
| xacro | URDF generation | yes | free |
| colcon | build | yes | free |
Install/build/debug: apt ros-jazzy-* on Ubuntu 24.04, colcon build, ros2 topic echo/list for debug — not run here (HOLD/installs).
— Agent 15
