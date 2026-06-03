from launch import LaunchDescription
from launch.actions import ExecuteProcess, TimerAction
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([

        # 1. Start Gazebo with underwater world
        ExecuteProcess(
            cmd=["gz", "sim", "-r",
                 "worlds/underwater_env.sdf"],
            output="screen"
        ),

        # 2. ROS-GZ bridge: sonar image topic
        Node(
            package="ros_gz_bridge",
            executable="parameter_bridge",
            arguments=[
                "/gz/sonar/image_raw@sensor_msgs/msg/Image[gz.msgs.Image",
                "/gz/sonar/pointcloud@sensor_msgs/msg/PointCloud2[gz.msgs.PointCloudPacked",
            ]
        ),

        # 3. Sonar ROS2 node (starts after 3s)
        TimerAction(period=3.0, actions=[
            Node(
                package="gz_sonar_plugin",
                executable="sonar_node.py",
                name="sonar_node",
                parameters=[{
                    "frequency": 400000.0,
                    "max_range": 100.0,
                    "beam_width": 30.0,
                }],
                output="screen"
            )
        ]),

        # 4. RViz2 visualization
        TimerAction(period=4.0, actions=[
            Node(
                package="rviz2",
                executable="rviz2",
                arguments=["-d", "config/sonar_view.rviz"]
            )
        ]),
    ])