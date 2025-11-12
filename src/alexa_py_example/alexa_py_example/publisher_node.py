import rclpy
from rclpy.node import Node 
from std_msgs.msg import String

class SimplePublisher(Node):
    def __init__(self):
        super().__init__('simple_publisher')
        self.pub_= self.create_publisher(String, 'chatter', 10)
        self.freq_ =1.0
        self.get_logger().info("publishing at %d hz" %self.freq_)  
        self.timer_= self.create_timer(1.0, self.callback)


    def callback(self):
        msg= String()
        msg.data= "hello ros2 " 
        self.pub_.publish(msg)

def main(args=None):
        rclpy.init(args=args)
        simple_publisher= SimplePublisher()
        rclpy.spin(simple_publisher)
        rclpy.shutdown()


if __name__ =='__main__':
        main()    
