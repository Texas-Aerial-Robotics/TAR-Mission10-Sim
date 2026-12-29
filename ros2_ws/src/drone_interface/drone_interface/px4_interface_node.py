#!/usr/bin/env python3
"""PX4-to-ROS 2 state adapter.

Real mode consumes PX4 uXRCE-DDS topics under /fmu/out. Mock mode is explicit
and publishes only zero/unknown values with a WARN diagnostic.
"""
import math
from typing import Any

import rclpy
from diagnostic_msgs.msg import DiagnosticStatus, KeyValue
from geometry_msgs.msg import PointStamped, QuaternionStamped, Vector3Stamped
from rclpy.node import Node
from sensor_msgs.msg import BatteryState


class Px4InterfaceNode(Node):
    def __init__(self) -> None:
        super().__init__('px4_interface')
        self.declare_parameter('use_mock', True)
        self.declare_parameter('frame_id', 'map')
        self.declare_parameter('publish_period', 0.1)

        use_mock_value = self.get_parameter('use_mock').value
        self._use_mock = (
            use_mock_value if isinstance(use_mock_value, bool)
            else str(use_mock_value).strip().lower() in ('1', 'true', 'yes', 'on')
        )
        self._frame_id = str(self.get_parameter('frame_id').value)
        self._position_pub = self.create_publisher(PointStamped, '/drone/position', 10)
        self._velocity_pub = self.create_publisher(Vector3Stamped, '/drone/velocity', 10)
        self._attitude_pub = self.create_publisher(QuaternionStamped, '/drone/attitude', 10)
        self._battery_pub = self.create_publisher(BatteryState, '/drone/battery', 10)
        self._status_pub = self.create_publisher(DiagnosticStatus, '/drone/status', 10)

        if self._use_mock:
            self.get_logger().warning(
                'PX4 interface is running in MOCK mode. Published values are not telemetry.'
            )
            self._timer = self.create_timer(
                float(self.get_parameter('publish_period').value), self._publish_mock
            )
        else:
            self._configure_px4_subscriptions()

    def _configure_px4_subscriptions(self) -> None:
        try:
            from px4_msgs.msg import BatteryStatus
            from px4_msgs.msg import VehicleAttitude
            from px4_msgs.msg import VehicleLocalPosition
            from px4_msgs.msg import VehicleStatus
        except ImportError as exc:
            raise RuntimeError(
                'Real PX4 mode requires px4_msgs built from the PX4-matched revision. '
                'Install the revision documented in ros2_ws/README.md, or use use_mock:=true.'
            ) from exc

        self.get_logger().info('Real PX4 mode: subscribing to /fmu/out uXRCE-DDS topics.')
        self.create_subscription(VehicleLocalPosition, '/fmu/out/vehicle_local_position', self._on_local_position, 10)
        self.create_subscription(VehicleAttitude, '/fmu/out/vehicle_attitude', self._on_attitude, 10)
        self.create_subscription(BatteryStatus, '/fmu/out/battery_status', self._on_battery, 10)
        self.create_subscription(VehicleStatus, '/fmu/out/vehicle_status', self._on_vehicle_status, 10)

    def _stamp(self) -> Any:
        return self.get_clock().now().to_msg()

    def _on_local_position(self, msg: Any) -> None:
        # PX4 local position is NED. Publish ENU-style geometry messages.
        stamp = self._stamp()
        position = PointStamped()
        position.header.stamp = stamp
        position.header.frame_id = self._frame_id
        position.point.x = float(msg.y)
        position.point.y = float(msg.x)
        position.point.z = float(-msg.z)
        self._position_pub.publish(position)

        velocity = Vector3Stamped()
        velocity.header.stamp = stamp
        velocity.header.frame_id = self._frame_id
        velocity.vector.x = float(msg.vy)
        velocity.vector.y = float(msg.vx)
        velocity.vector.z = float(-msg.vz)
        self._velocity_pub.publish(velocity)

    def _on_attitude(self, msg: Any) -> None:
        attitude = QuaternionStamped()
        attitude.header.stamp = self._stamp()
        attitude.header.frame_id = 'base_link'
        q = list(msg.q)
        if len(q) >= 4:
            attitude.quaternion.w = float(q[0])
            attitude.quaternion.x = float(q[1])
            attitude.quaternion.y = float(q[2])
            attitude.quaternion.z = float(q[3])
        self._attitude_pub.publish(attitude)

    def _on_battery(self, msg: Any) -> None:
        battery = BatteryState()
        battery.header.stamp = self._stamp()
        battery.header.frame_id = 'base_link'
        battery.voltage = float(getattr(msg, 'voltage_v', math.nan))
        battery.current = float(getattr(msg, 'current_a', math.nan))
        remaining = float(getattr(msg, 'remaining', math.nan))
        battery.percentage = remaining if 0.0 <= remaining <= 1.0 else math.nan
        battery.power_supply_status = BatteryState.POWER_SUPPLY_STATUS_UNKNOWN
        self._battery_pub.publish(battery)

    def _on_vehicle_status(self, msg: Any) -> None:
        status = DiagnosticStatus()
        status.level = DiagnosticStatus.OK
        status.name = 'PX4 vehicle status'
        status.message = (
            f'PX4 nav_state={getattr(msg, "nav_state", "unknown")} '
            f'arming_state={getattr(msg, "arming_state", "unknown")}'
        )
        status.values = [
            KeyValue(key='source', value='px4_uxrce_dds'),
            KeyValue(key='failsafe', value=str(getattr(msg, 'failsafe', 'unknown'))),
        ]
        self._status_pub.publish(status)

    def _publish_mock(self) -> None:
        stamp = self._stamp()
        position = PointStamped()
        position.header.stamp = stamp
        position.header.frame_id = self._frame_id
        self._position_pub.publish(position)

        velocity = Vector3Stamped()
        velocity.header.stamp = stamp
        velocity.header.frame_id = self._frame_id
        self._velocity_pub.publish(velocity)

        attitude = QuaternionStamped()
        attitude.header.stamp = stamp
        attitude.header.frame_id = 'base_link'
        attitude.quaternion.w = 1.0
        self._attitude_pub.publish(attitude)

        battery = BatteryState()
        battery.header.stamp = stamp
        battery.header.frame_id = 'base_link'
        battery.voltage = math.nan
        battery.current = math.nan
        battery.percentage = math.nan
        battery.power_supply_status = BatteryState.POWER_SUPPLY_STATUS_UNKNOWN
        self._battery_pub.publish(battery)

        status = DiagnosticStatus()
        status.level = DiagnosticStatus.WARN
        status.name = 'PX4 vehicle status'
        status.message = 'MOCK ONLY: PX4 uXRCE-DDS bridge is not connected'
        status.values = [KeyValue(key='source', value='mock')]
        self._status_pub.publish(status)


def main(args=None) -> None:
    rclpy.init(args=args)
    node = Px4InterfaceNode()
    try:
        rclpy.spin(node)
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()

