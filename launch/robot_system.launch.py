#!/usr/bin/env python3

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

def generate_launch_description():
    # Аргументы для имен узлов и топиков
    pub_name_arg = DeclareLaunchArgument('pub_name', default_value='even_pub')
    sub_name_arg = DeclareLaunchArgument('sub_name', default_value='overflow_listener')
    main_topic_arg = DeclareLaunchArgument('main_topic', default_value='even_numbers')
    overflow_topic_arg = DeclareLaunchArgument('overflow_topic', default_value='overflow')

    pub_name = LaunchConfiguration('pub_name')
    sub_name = LaunchConfiguration('sub_name')
    main_topic = LaunchConfiguration('main_topic')
    overflow_topic = LaunchConfiguration('overflow_topic')

    return LaunchDescription([
        pub_name_arg,
        sub_name_arg,
        main_topic_arg,
        overflow_topic_arg,

        # Публикатор: частота 8 Гц, порог 80
        Node(
            package='super_roman_study_pkg',
            executable='even_number_publisher',
            name=pub_name,
            output='screen',
            parameters=[{
                'publish_frequency': 8.0,       # Из задания
                'overflow_threshold': 80,       # Из задания
                'main_topic': main_topic,
                'overflow_topic': overflow_topic
            }]
        ),

        # Слушатель
        Node(
            package='super_roman_study_pkg',
            executable='overflow_listener',
            name=sub_name,
            output='screen',
            remappings=[('overflow', overflow_topic)] # Подменяем топик, если задан аргумент
        ),
    ])