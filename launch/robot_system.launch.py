#!/usr/bin/env python3

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

def generate_launch_description():
    # 1. Объявляем аргументы, которые можно менять при запуске
    pub_node_name_arg = DeclareLaunchArgument('pub_node_name', default_value='even_pub', description='Имя публикатора')
    sub_node_name_arg = DeclareLaunchArgument('sub_node_name', default_value='overflow_listener', description='Имя слушателя')
    main_topic_arg = DeclareLaunchArgument('main_topic', default_value='/even_numbers', description='Основной топик')
    overflow_topic_arg = DeclareLaunchArgument('overflow_topic', default_value='/overflow', description='Топик переполнения')

    # 2. Получаем значения аргументов
    pub_name = LaunchConfiguration('pub_node_name')
    sub_name = LaunchConfiguration('sub_node_name')
    main_topic = LaunchConfiguration('main_topic')
    overflow_topic = LaunchConfiguration('overflow_topic')

    return LaunchDescription([
        pub_node_name_arg,
        sub_node_name_arg,
        main_topic_arg,
        overflow_topic_arg,

        # 3. Запускаем публикатор
        Node(
            package='super_roman_study_pkg',
            executable='even_number_publisher',
            name=pub_name,
            output='screen',
            parameters=[{
                'publish_frequency': 8.0,  # частота 8 Гц (из задания)
                'overflow_threshold': 80,  # порог 80 (из задания)
                'main_topic': main_topic,
                'overflow_topic': overflow_topic
            }]
        ),

        # 4. Запускаем слушатель
        Node(
            package='super_roman_study_pkg',
            executable='overflow_listener',
            name=sub_name,
            output='screen',
            remappings=[
                # Переназначаем топик переполнения в слушателе, чтобы он совпадал с публикатором
                ('/overflow', overflow_topic)
            ]
        ),
    ])