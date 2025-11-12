import rclpy
from rclpy.node import Node
from rcl_interfaces.msg import SetParametersResult
from rclpy.parameter import Parameter

class SimpleParameter(Node):
    def __init__(self):
        super().__init__('simple_parameter')
        self.param_1 = self.declare_parameter("simple_int_param", 10.0)
        self.param_2 = self.declare_parameter("simple_string_param", "mansi")
        self.add_on_set_parameters_callback(self.param_callback)

    def param_callback(self, params):
        result =SetParametersResult()
        for param in params:
            if param.name=="simple_int_param" and param.type ==Parameter.Type.INTEGER:
                self.get_logger().info("param simple_int_param changed its value is :%d" %param.value)

                result.successful= True

            if param.name=="simple_string_param" and param.type ==Parameter.Type.STRING:
                self.get_logger().info("param simple_string_param changed its value is :%d" %param.value)

                result.successful= True
    
            return result 

def main(args=None):
    rclpy.init(args=args)
    node = SimpleParameter()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__=='__main__':
    main()        
