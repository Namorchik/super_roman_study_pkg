#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32

class EvenNumberPublisher(Node):

     def __init__(self):
        super().__init__('even_pub')
        
        # 1. Объявляем параметры
        self.declare_parameter('publish_frequency', 10.0)
        self.declare_parameter('overflow_threshold', 100)
        self.declare_parameter('main_topic', 'even_numbers')
        self.declare_parameter('overflow_topic', 'overflow')
        
        # 2. Читаем их
        freq = self.get_parameter('publish_frequency').value
        threshold = self.get_parameter('overflow_threshold').value
        main_topic = self.get_parameter('main_topic').value
        overflow_topic = self.get_parameter('overflow_topic').value

        # 3. Создаем публикаторы 
        self.publisher = self.create_publisher(Int32, main_topic, 10)
        self.overflow_publisher = self.create_publisher(Int32, overflow_topic, 10)

        # 4. Таймер и счетчик
        timer_period = 1.0 / freq  
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.current_number = 0
        self.threshold = threshold 
        
        self.get_logger().info("Узел even_pub запущен!")

     def timer_callback(self):
        # Сначала создаем и отправляем обычное сообщение
        msg = Int32()
        msg.data = self.current_number
        self.publisher.publish(msg)
        self.get_logger().info(f'Отправлено: {str(msg.data)}')

        if self.current_number >= self.threshold:

            overflow_msg = Int32()
            overflow_msg.data = self.current_number
            self.overflow_publisher.publish(overflow_msg)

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