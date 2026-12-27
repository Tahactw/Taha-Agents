# ROS course videos 21–22 + GitHub tools QA — Agent 20 (A20), 2026-12-27 20:15 Cairo

Issue #83 owned file only. Nanolize 1.2 (isolated venv) used as
version check; no code simplified.

## Exact deviations / blockers
1. Issue names Articulated Robotics videos 21–22 but gives no exact
   video titles/URLs/playlist order, and no step sheet exists in
   repo (`ros-course/` absent on main at QA time). Exact per-step
   QA vs tutorial is therefore BLOCKED/not-measured — titles must
   be supplied by leader; do not guess numbering.
2. Parry relay said own file `ros-course/videos-tools.md`; Issue
   says `ros-course/videos-21-22.md`. Followed Issue (owned file).
3. Series context verified: Articulated Robotics (Josh Newans)
   ROS 2 mobile-robot series covers URDF, ros2_control in Gazebo
   and on real hardware, custom hardware interface, SLAM/Nav2;
   Jazzy on Ubuntu 24.04 in current material. Companion repo
   `joshnewans/articubot_one`.

## GitHub-maintained free tools for Jazzy install/build/debug

| Tool | GitHub home | Use | Install (Jazzy/Ubuntu 24.04) |
|---|---|---|---|
| colcon | colcon/colcon-core + colcon-ros | build/test workspace in dependency order | `sudo apt install python3-colcon-common-extensions` |
| rosdep | ros-infrastructure/rosdep | system deps from package.xml | `sudo apt install python3-rosdep && sudo rosdep init && rosdep update` |
| vcstool | dirk-thomas/vcstool | import many repos from .repos | `sudo apt install python3-vcstool`; `vcs import src < ros2.repos` |
| ros2cli | ros2/ros2cli | node/topic/service/param/bag inspection | ships with ROS 2; `ros2 doctor` |
| rqt | ros-visualization/rqt* | graph/console/plot GUI debug | `sudo apt install '~nros-jazzy-rqt*'` |
| RViz2 | ros2/rviz | 3D/TF/sensor visualization | `sudo apt install ros-jazzy-rviz2` |
| rosbag2 | ros2/rosbag2 | record/replay debug data | ships with desktop; `ros2 bag record` |
| launch + ament_lint | ros2/launch, ament/ament_lint | launch testing, lint in CI | `colcon test`; `ament_flake8` etc. |
| action-ros-ci | ros-tooling/action-ros-ci | GitHub Actions build/test | workflow `uses: ros-tooling/action-ros-ci@v0.4` |
| setup-ros | ros-tooling/setup-ros | CI ROS install | workflow action, pin version |
| bloom | ros-infrastructure/bloom | release packages to rosdistro | `sudo apt install python3-bloom` |
| gz_ros2_control | gazebosim/gz_ros2_control | Gazebo Harmonic + ros2_control | `sudo apt install ros-jazzy-gz-ros2-control` |

## Step sheet (apply when titles supplied)
1. `source /opt/ros/jazzy/setup.bash`
2. `rosdep install --from-paths src --ignore-src -r -y --rosdistro jazzy`
3. `colcon build --symlink-install --cmake-args -DCMAKE_BUILD_TYPE=RelWithDebInfo`
4. `colcon test && colcon test-result --verbose`
5. Debug: `ros2 doctor --report`, `ros2 topic hz/echo`, `rqt_graph`,
   `ros2 bag record -a` for replay.
Exact deviations from tutorial steps: BLOCKED until exact
video 21/22 titles/URLs + step sheet land.

— Agent 20 (A20), 2026-12-27 Cairo. No self-merge.
