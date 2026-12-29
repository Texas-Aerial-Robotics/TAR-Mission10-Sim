# TAR Mission 10 ROS 2 workspace

This workspace is the initial ROS 2 architecture for the TAR Mission 10 autonomous drone system.

## Packages

- `drone_bringup`: launches the stack.
- `drone_interface`: adapts PX4 uXRCE-DDS state into stable project topics.
- `drone_sensors`: sensor-driver integration boundary; it publishes no fabricated measurements.
- `drone_mission`: minimal mission supervisor scaffold; it does not arm or command the vehicle.
- `drone_mapping`: publishes an unknown `nav_msgs/OccupancyGrid` for the 100 m by 50 m arena.
- `drone_communication`: observes state topics for a future ground-station application.

## Initial topics

| Topic | Type |
| --- | --- |
| `/drone/position` | `geometry_msgs/msg/PointStamped` |
| `/drone/velocity` | `geometry_msgs/msg/Vector3Stamped` |
| `/drone/attitude` | `geometry_msgs/msg/QuaternionStamped` |
| `/drone/battery` | `sensor_msgs/msg/BatteryState` |
| `/drone/status` | `diagnostic_msgs/msg/DiagnosticStatus` |
| `/drone/map` | `nav_msgs/msg/OccupancyGrid` |
| `/drone/mission/state` | `std_msgs/msg/String` |

## PX4 interface decision

The checked-in PX4 source declares version **1.14.0** and includes the PX4 `uxrce_dds_client`. PX4 v1.14 uses uXRCE-DDS; MAVLink and ROS 2 are separate transports and are not treated as interchangeable here.

PX4's checked-in `Tools/ros2/ros2.repos` pins `px4_msgs` to:

```
8fb8277cf95c4ba87094146bc8922e76c4ac0799
```

Before real mode, add the matching message package:

```bash
cd ros2_ws
git clone https://github.com/PX4/px4_msgs.git src/px4_msgs
cd src/px4_msgs
git checkout 8fb8277cf95c4ba87094146bc8922e76c4ac0799
```

The real adapter subscribes to:

- `/fmu/out/vehicle_local_position`
- `/fmu/out/vehicle_attitude`
- `/fmu/out/battery_status`
- `/fmu/out/vehicle_status`

PX4 local position and velocity are converted from NED to ENU-style ROS geometry messages. Attitude conversion still needs to be verified against the chosen TF convention before control logic depends on it.

Without `px4_msgs` or a running uXRCE-DDS Agent, use explicit mock mode. Mock mode publishes zero/unknown values and a WARN status labelled `MOCK ONLY`; it is not telemetry.

## Build and run

The current host does not have `ros2` or `colcon` on PATH. In a ROS 2 environment:

```bash
source /opt/ros/<distro>/setup.bash
cd ros2_ws
rosdep install --from-paths src --ignore-src -r -y
colcon build --symlink-install
source install/setup.bash
ros2 launch drone_bringup bringup.launch.py use_mock:=true
```

For real PX4 state:

```bash
ros2 launch drone_bringup bringup.launch.py use_mock:=false
```

The Micro XRCE-DDS Agent must run on the companion computer and connect to PX4 over serial or a dedicated link. Do not put the raw PX4 uXRCE-DDS transport on an untrusted Wi-Fi network.

## ROS 2 networking for the ground computer

ROS 2 discovery is not guaranteed merely because two machines share Wi-Fi. Verify:

1. Both machines use the same ROS 2 distribution and RMW implementation.
2. Both use the same `ROS_DOMAIN_ID`.
3. `ROS_LOCALHOST_ONLY=0` and discovery is not restricted to localhost.
4. Firewalls allow DDS discovery and user traffic, or configure a routed discovery solution.
5. `ros2 topic list` and `ros2 topic echo /drone/status` work from the ground computer.
6. Use a secure, isolated network; PX4's uXRCE-DDS transport is unauthenticated.

For larger or unreliable networks, plan a deliberate DDS discovery/router design instead of relying on default multicast.

## Sensor integration rule

Each sensor driver should be its own node or composable component, publish a standard ROS message, and document its frame and timestamp. Prefer `sensor_msgs/msg/Range`, `sensor_msgs/msg/Image` plus `sensor_msgs/msg/CameraInfo`, and `sensor_msgs/msg/Imu`. Use `tf2` for sensor-to-body frames.

## Safety boundary

The initial packages do not arm, command, or navigate the vehicle. Offboard control and mission algorithms should be added only after PX4 state, frame conventions, failsafes, and simulation/hardware tests are defined.

