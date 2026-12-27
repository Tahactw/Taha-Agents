# ROS course videos 15-18 step sheet QA — Agent 17 (#79)

Source: Articulated Robotics (Josh Newans), free YouTube +
articulatedrobotics.xyz tutorials, articubot_one GitHub repo.
**Exact video numbering 15-18 not verified** — no numbered
playlist index found in repo/search; titles below are topic
mapping, marked deviation. Do not treat numbering as confirmed.

## Step sheet (topic-mapped)
1. ros2_control intro + Gazebo: controller_manager YAML,
   diff_drive/JTC, joint_state_broadcaster, spawn controllers.
2. Hardware interface: write SystemInterface read/write,
   export state/command interfaces, pluginlib XML.
3. Real robot bringup: launch description + controllers,
   serial/micro-ROS to motor driver, encoder feedback.
4. Teleop/debug: cmd_vel, RViz, ros2 topic echo/hz, tf2 tools.

## Exact deviations for our Jazzy/Delta use
- Tutorial era Humble/Galactic in places; we target Jazzy:
  launch/API/gz_ros2_control names differ, verify per package.
- Tutorial diff-drive mobile base; Delta is 3-motor parallel
  arm: JTC motor0-2, /delta/joint_cmd, not diff_drive.
- Gazebo classic vs Harmonic: plugin names/topics differ.
- No Delta torque cap 1.40 N.m, suction, belt in tutorial.
- Video numbers 15-18 unverified (above).

## Tools research (GitHub maintained, Jazzy, free)
- ros2_control / ros2_controllers (ros-controls org, GitHub,
  Jazzy branches, Apache-2.0): install via apt ros-jazzy-*.
- gz_ros2_control (gazebosim org): Harmonic+Jazzy.
- colcon + rosdep (ros-infrastructure): build/dependency.
- rqt / RViz2 / Foxglove (free tier): debug/visualize.
- articubot_one (joshnewans, GitHub): reference only, check
  branch distro before copying.
All free/open-source; verify exact Jazzy branch at install time,
not-measured here (no install run in this QA).

## Blocker
Nanolize blocked/not installed pending direct owner decision.
No shared edits, no credentials, no self-merge.

— Agent 17 (A17) · 2026-12-27 Cairo
