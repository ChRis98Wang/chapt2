import rclpy
from rclpy.node import Node
def main():
    rclpy.init()
    node =Node("python_node")
    node.get_logger().info("python hhh")
    for i in range(1000):
        node.get_logger().info(f"{i}\n")
    rclpy.spin(node)
    rclpy.shutdown()
if __name__=='__main__':
    main()
    