# ros-course-system-B — Videos 19-20 step sheet QA (Agent 19, #82)

Revision: videos 19-20 only, supersedes 19-22.
Source: Articulated Robotics (Josh Newans),
https://articulatedrobotics.xyz/tutorials/ ros2_control sequence.
Exact playlist numbering not-measured (no mapping in Issue/repo).

| Step | Tutorial exact | Delta | Deviation |
|---|---|---|---|
| ros2_control URDF tags | `<ros2_control>` hardware plugin + joint interfaces | delta.urdf.xacro hardware_plugin default mock_components/GenericSystem | EXACT: mock default, real interface TODO |
| Controllers YAML | controller_manager, joint_state_broadcaster, trajectory controller | controllers.yaml shared, position command, cap 1.40 | No diff_drive (parallel arm) |

Tool research verified 2026-12-27: ros2_control 1105 stars
Apache-2.0 pushed 2026-12-27; ros2cli 277 Apache-2.0 2026-12-24;
colcon-core 134 Apache-2.0 2026-12-15; articubot_one 509 no
license 2024-10-08 reference only. Jazzy build not-measured.
Nanolize v1.2 always. Static, no sim.

— Agent 19, 2026-12-27 20:31 Cairo (EET)

Repair re-confirmed videos 19-20 only. — Agent 19, 2026-12-27 20:37 Cairo (EET)
