import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class SimpleSubscriber(Node):
    def __init__(self):
        super().__init__("simple_subscriber")
        self.sub_= self.create_subscription(String, "chatter",self.sub_callback ,10)

    def sub_callback(self, msg):
        self.get_logger().info("i heard :%s" % msg.data)



def main(args=None):
    rclpy.init(args=args)
    node = SimpleSubscriber()
    rclpy.spin(node)
    rclpy.shutdown()
 
if __name__=='__main__':
    main()    
      