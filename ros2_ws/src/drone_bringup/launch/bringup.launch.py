from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():
    use_mock = LaunchConfiguration('use_mock')
    return LaunchDescription([
        DeclareLaunchArgument(
            'use_mock',
            default_value='true',
            description='Use explicit mock PX4 state instead of real /fmu/out topics.',
        ),
        Node(
            package='drone_interface',
            executable='px4_interface',
            name='px4_interface',
            parameters=[{'use_mock': ParameterValue(use_mock, value_type=bool)}],
            output='screen',
        ),
        Node(package='drone_sensors', executable='sensor_manager', output='screen'),
        Node(package='drone_mission', executable='mission_manager', output='screen'),
        Node(package='drone_mapping', executable='mapping_manager', output='screen'),
        Node(package='drone_communication', executable='ground_station_bridge', output='screen'),
    ])

