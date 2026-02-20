import rclpy
from rclpy.node import Node
from std_msgs.msg import String, Int8


class Talker(Node):
    def __init__(self):
        super().__init__('numeric_talker')
        self.publisher1 = self.create_publisher(String, 'chatter', 10)
        self.publisher2 = self.create_publisher(Int8, 'numeric_chatter', 10)

        timer_in_seconds = 0.5
        self.timer = self.create_timer(timer_in_seconds, self.talker_callback)
        self.counter1 = 0
        self.counter2 = 0

    def talker_callback(self):
        msg1 = String()
        msg2 = Int8()

        msg1.data = f'Hello World, {self.counter1}'
        msg2.data = self.counter2

        self.publisher1.publish(msg1)
        self.publisher2.publish(msg2)

        self.get_logger().info(f'Publishing: {msg1.data}')
        self.get_logger().info(f'Publishing: {msg2.data}')
        self.counter1 += 1
        self.counter2 = (self.counter2 + 1) % 128



def main(args=None):
    rclpy.init(args=args)
    
    numeric_talker = Talker()
    rclpy.spin(numeric_talker)


if __name__ == '__main__':
    main()