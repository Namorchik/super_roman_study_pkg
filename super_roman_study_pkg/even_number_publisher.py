#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32

class EvenNumberPublisher(Node):
    def __init__(self):
        super().__init__('even_pub')
        
        # 1. Объявляем параметры (с значениями по умолчанию)
        self.declare_parameter('publish_frequency', 10.0)
        self.declare_parameter('overflow_threshold', 100)
        self.declare_parameter('main_topic', '/even_numbers')
        self.declare_parameter('overflow_topic', '/overflow')
        
        # 2. Читаем их
        self.freq = self.get_parameter('publish_frequency').value
        self.threshold = self.get_parameter('overflow_threshold').value
        main_topic = self.get_parameter('main_topic').value
        overflow_topic = self.get_parameter('overflow_topic').value

        # 3. Создаем публикаторы на основе параметров
        self.publisher_ = self.create_publisher(Int32, main_topic, 10)
        self.overflow_publisher_ = self.create_publisher(Int32, overflow_topic, 10)
        
        # 4. Таймер на основе параметра частоты
        self.timer = self.create_timer(1.0 / self.freq, self.timer_callback)
        self.current_number = 0

    def timer_callback(self):
        msg = Int32()
        msg.data = self.current_number
        self.publisher_.publish(msg)
        self.get_logger().info(f'Публикую: {msg.data}')
        
        # Используем параметр порога
        if self.current_number >= self.threshold:
            overflow_msg = Int32()
            overflow_msg.data = self.current_number
            self.overflow_publisher_.publish(overflow_msg)
            self.get_logger().warn(f'Переполнение! Отправлено: {overflow_msg.data}')
            self.current_number = 0
        else:
            self.current_number += 2

def main(args=None):
    rclpy.init(args=args)
    node = EvenNumberPublisher()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()