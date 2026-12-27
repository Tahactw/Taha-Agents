# ros-course-system-B — Videos 19-22 step sheet QA (Agent 19, #82)

Source: Articulated Robotics (Josh Newans) mobile-robot series,
https://articulatedrobotics.xyz/tutorials/ — URDF -> Gazebo ->
ros2_control concepts -> ros2_control on real hardware -> hardware
interface. Exact playlist numbering for "videos 19-22" is
**not-measured**: no numbered playlist mapping was in the Issue or
repo, so steps below map to the tutorial sequence in that range and
deviations are marked exact. Do not renumber silently.

## Step QA vs tutorial exact

| Step | Tutorial exact | Delta application | Deviation |
|---|---|---|---|
| ros2_control tags in URDF/xacro | `<ros2_control>` + hardware plugin, joint command/state interfaces | `ros2/delta_description/urdf/delta.urdf.xacro` hardware_plugin arg, default mock_components/GenericSystem | EXACT deviation: tutorial uses gz_ros2_control/GazeboSystem then real hardware; Delta defaults mock, real hardware_interface TODO |
| Controllers YAML | controller_manager update_rate, joint_state_broadcaster, diff_drive/joint_trajectory controller types | `ros2/delta_description/config/controllers.yaml` shared sim/hardware, position command | Deviation: Delta is 3-motor parallel arm, no diff_drive; trajectory/position only |
| Spawner commands | `ros2 run controller_manager spawner <controller>` | Documented in START_HERE unverified-needs-Jazzy | Not run here: no Jazzy host, not-measured |
| Hardware interface lifecycle | on_init/on_configure/on_activate/read/write | Not implemented in Delta | BLOCKER exact: mock only |
| Effort/joint limits | Set per motor datasheet | Cap 1.40 N·m pinned SPEC/check_constants PASS | Delta-specific, stricter than tutorial example |
| Build | colcon build --symlink-install, source install/setup.bash | START_HERE colcon packages-select documented | Unverified on Jazzy host |

## GitHub tool research (verified 2026-12-27, free)

| Tool | Repo | Stars | License | Last push | Use |
|---|---|---|---|---|---|
| ros2_control | https://github.com/ros-controls/ros2_control | 1105 | Apache-2.0 | 2026-12-27 | Jazzy controllers/hardware interfaces, install/build/debug |
| ros2cli | https://github.com/ros2/ros2cli | 277 | Apache-2.0 | 2026-12-24 | ros2 topic/control debug CLI |
| colcon | https://github.com/colcon/colcon-core | 134 | Apache-2.0 | 2026-12-15 | Workspace build |
| articubot_one | https://github.com/joshnewans/articubot_one | 509 | none stated | 2024-10-08 | Tutorial companion template; stale, license blocker for copying |

All maintained except articubot_one (2024, no license — reference
only, do not copy). Jazzy: ros2_control/ros2cli/colcon support Jazzy
via rosdistro; exact Jazzy branch build not-measured here.

Nanolize v1.2 isolated venv used for inspect. Static, no sim.

— Agent 19, 2026-12-27 20:22 Cairo (EET)
