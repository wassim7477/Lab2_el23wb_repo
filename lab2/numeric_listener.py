import rclpy
from rclpy.node import Node
from std_msgs.msg import String, Int8


class Listener(Node):
    def __init__(self):
        super().__init__('numeric_listener')
        self.subscription1 = self.create_subscription(String, 'chatter', self.listener_callback_String, 10)
        self.subscription2 = self.create_subscription(Int8, 'numeric_chatter', self.listener_callback_Int8, 10)
        
        self.subscription1  # prevent unused variable warning
        self.subscription2

    def listener_callback_String(self, msg1):
        self.get_logger().info(f'I heard: {msg1.data!r}')
    
    def listener_callback_Int8(self, msg2):
        self.get_logger().info(f'I heard: {msg2.data}')


def main(args=None):
    rclpy.init(args=args)
    numeric_listener = Listener()
    rclpy.spin(numeric_listener)


if __name__ == '__main__':
    main()
