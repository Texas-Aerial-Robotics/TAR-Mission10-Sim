#!/usr/bin/env python3
"""Sensor integration boundary.

This node deliberately publishes no fabricated sensor measurements. Add a driver
for each physical/simulated sensor and publish its standard ROS message type.
"""
from rclpy.node import Node
import rclpy


class SensorManagerNode(Node):
    def __init__(self) -> None:
        super().__init__('sensor_manager')
        self.declare_parameter('sensor_namespace', '/drone/sensors')
        self.declare_parameter('distance_sensor_topics', [])
        self.declare_parameter('camera_topics', [])
        self.get_logger().info('Sensor infrastructure ready; no sensor drivers are connected yet.')
        self.get_logger().info(
            'Integrate sensors with sensor_msgs/Range, sensor_msgs/Image, '
            'sensor_msgs/Imu, and sensor_msgs/CameraInfo.'
        )


def main(args=None) -> None:
    rclpy.init(args=args)
    node = SensorManagerNode()
    try:
        rclpy.spin(node)
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()

