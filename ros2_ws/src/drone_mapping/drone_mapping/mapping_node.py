"""Initial occupancy-grid architecture for the IARC arena."""
from nav_msgs.msg import OccupancyGrid
from rclpy.node import Node
from rclpy.qos import DurabilityPolicy, QoSProfile
import rclpy


class MappingNode(Node):
    def __init__(self) -> None:
        super().__init__('mapping_manager')
        self.declare_parameter('arena_width_m', 100.0)
        self.declare_parameter('arena_height_m', 50.0)
        self.declare_parameter('resolution_m', 0.1)
        self._map_pub = self.create_publisher(
            OccupancyGrid,
            '/drone/map',
            QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL),
        )
        self.create_timer(1.0, self._publish_initial_map)
        self.get_logger().info(
            'Mapping scaffold ready: publishing an unknown 100 x 50 meter grid; '
            'sensor fusion and search algorithms are not implemented.'
        )

    def _publish_initial_map(self) -> None:
        width_m = float(self.get_parameter('arena_width_m').value)
        height_m = float(self.get_parameter('arena_height_m').value)
        resolution = float(self.get_parameter('resolution_m').value)
        width = max(1, int(round(width_m / resolution)))
        height = max(1, int(round(height_m / resolution)))

        grid = OccupancyGrid()
        grid.header.stamp = self.get_clock().now().to_msg()
        grid.header.frame_id = 'map'
        grid.info.resolution = resolution
        grid.info.width = width
        grid.info.height = height
        grid.info.origin.position.x = -width_m / 2.0
        grid.info.origin.position.y = -height_m / 2.0
        grid.data = [-1] * (width * height)
        self._map_pub.publish(grid)


def main(args=None) -> None:
    rclpy.init(args=args)
    node = MappingNode()
    try:
        rclpy.spin(node)
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()

