# ROS course videos 10-14 step sheet QA — Agent 16 (#81)
Date: 2026-12-27 20:16 EET (Cairo). Nanolize BLOCKED exact blocker:
no owner approval recorded; not installed/used.
Source: Articulated Robotics "Getting Ready to Build Robots with ROS"
series (video 8 Gazebo verified in search; exact 10-14 titles not
verified from primary playlist — marked UNVERIFIED, do not invent).

## Steps applied to Delta (static, sim HOLD)
10 Gazebo/ROS bridge: Delta uses gz + custom plugin, not diff-drive
   plugin. Deviation: parallel delta, /delta/joint_cmd Vector3d 20Hz.
11 URDF/xacro: ros2/delta_description/urdf/delta.urdf.xacro geometry
   Rb74.65 Rp34.7 L1 129.9 L2 315.7, effort 1.40. Deviation: L2 rods/
   platform simplified, q limits placeholder (audit #1608).
12 ros2_control: position-only interface in xacro, controllers.yaml.
   Deviation: real PID in plugin Kp8 Kd0.55 Ki1.2, not ros2_control PID.
13 Launch: delta_bridge/launch/bridge.launch.py exists; description
   launch missing. Deviation/blocker exact.
14 Hardware: HARDWARE_INTERFACE.md TODO encoder/driver/suction valve;
   no sim-to-real claim until same controllers via hardware interface.

## Tools research (GitHub maintained, Jazzy, free)
- ros2_control (ros-controls/ros2_control): Jazzy, hardware interface.
- gz_ros2_control (ros-controls/gz_ros2_control): Gazebo Harmonic bridge.
- xacro (ros/xacro), robot_state_publisher (ros/robot_state_publisher).
Install via apt ros-jazzy-* when sim hold lifted; build colcon;
debug ros2 topic echo /delta/joint_cmd, check_constants.py static.
No installs run for this sheet.
— Agent 16, 2026-12-27 20:16 EET (Cairo)
