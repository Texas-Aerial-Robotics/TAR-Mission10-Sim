"""Ground-station bridge scaffold.

This uses ROS 2 DDS topics and does not pretend to provide a network transport.
The ROS 2/DDS network must be configured and tested separately on both machines.
"""
from diagnostic_msgs.msg import DiagnosticStatus
from geometry_msgs.msg import PointStamped
from rclpy.node import Node
from sensor_msgs.msg import BatteryState
import rclpy


class GroundStationBridgeNode(Node):
    def __init__(self) -> None:
        super().__init__('ground_station_bridge')
        self._last_seen = {}
        self.create_subscription(PointStamped, '/drone/position', lambda msg: self._seen('position'), 10)
        self.create_subscription(BatteryState, '/drone/battery', lambda msg: self._seen('battery'), 10)
        self.create_subscription(DiagnosticStatus, '/drone/status', lambda msg: self._seen('status'), 10)
        self.create_timer(5.0, self._report)
        self.get_logger().info(
            'Ground-station bridge ready. ROS 2 discovery, DDS domain, firewall, and Wi-Fi '
            'configuration must be validated on the companion and ground computer.'
        )

    def _seen(self, topic: str) -> None:
        self._last_seen[topic] = self.get_clock().now()

    def _report(self) -> None:
        topics = ', '.join(sorted(self._last_seen)) or 'none'
        self.get_logger().info(f'Ground-station topics observed: {topics}')


def main(args=None) -> None:
    rclpy.init(args=args)
    node = GroundStationBridgeNode()
    try:
        rclpy.spin(node)
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()

