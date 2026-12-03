#!/usr/bin/env python3

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, OpaqueFunction
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

def generate_launch_description():
    mode_arg = DeclareLaunchArgument('mode', default_value='slow', description='Режим: fast или slow')

    def launch_nodes(context, *args, **kwargs):
        # Получаем выбранный режим
        mode = LaunchConfiguration('mode').perform(context)
        
        # Выбираем параметры в зависимости от режима (как в подсказке из методички)
        if mode == 'fast':
            freq, threshold, topic = 20.0, 50, '/even_numbers_fast'
        else:
            freq, threshold, topic = 5.0, 150, '/even_numbers_slow'
            
        even_pub = Node(
            package='super_roman_study_pkg',
            executable='even_number_publisher',
            name='even_pub',
            output='screen',
            parameters=[{
                'publish_frequency': freq,
                'overflow_threshold': threshold,
                'main_topic': topic
            }]
        )
        
        listener = Node(
            package='super_roman_study_pkg',
            executable='overflow_listener',
            name='overflow_listener',
            output='screen'
        )
        return [even_pub, listener]

    return LaunchDescription([
        mode_arg,
        OpaqueFunction(function=launch_nodes)
    ])