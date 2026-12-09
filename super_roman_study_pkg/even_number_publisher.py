#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32

class EvenNumberPublisher(Node):

    def __init__(self):
        super().__init__('even_pub')

        self.publisher = self.create_publisher(Int32, '/even_numbers', 10)

        self.overflow_publisher = self.create_publisher(Int32, '/overflow', 10)

        timer_period = 0.1 
        self.timer = self.create_timer(timer_period, self.timer_callback)

        self.current_number = 0
        self.get_logger().info("Узел even_pub запущен!")

    def timer_callback(self):
        # Сначала создаем и отправляем обычное сообщение
        msg = Int32()
        msg.data = self.current_number
        self.publisher.publish(msg)
        self.get_logger().info(f'Отправлено: {str(msg.data)}')

        if self.current_number >= 100:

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