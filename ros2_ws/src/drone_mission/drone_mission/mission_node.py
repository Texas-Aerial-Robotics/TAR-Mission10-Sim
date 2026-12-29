"""Minimal mission supervisor scaffold."""
from diagnostic_msgs.msg import DiagnosticStatus
from rclpy.node import Node
from std_msgs.msg import String
import rclpy


class MissionNode(Node):
    def __init__(self) -> None:
        super().__init__('mission_manager')
        self._latest_status = None
        self._state_pub = self.create_publisher(String, '/drone/mission/state', 10)
        self.create_subscription(DiagnosticStatus, '/drone/status', self._on_status, 10)
        self.create_timer(1.0, self._publish_state)
        self.get_logger().info('Mission scaffold ready; flight commands are intentionally disabled.')

    def _on_status(self, msg: DiagnosticStatus) -> None:
        self._latest_status = msg

    def _publish_state(self) -> None:
        state = String()
        if self._latest_status is None:
            state.data = 'WAITING_FOR_FLIGHT_CONTROLLER'
        elif self._latest_status.level == DiagnosticStatus.WARN:
            state.data = 'WAITING_FOR_VALID_PX4_TELEMETRY'
        else:
            state.data = 'READY_FOR_MISSION_LOGIC'
        self._state_pub.publish(state)


def main(args=None) -> None:
    rclpy.init(args=args)
    node = MissionNode()
    try:
        rclpy.spin(node)
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()

