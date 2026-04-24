import rclpy
from rclpy.lifecycle import LifecycleNode, TransitionCallbackReturn
from rclpy.lifecycle import State
from std_msgs.msg import String

class RobotLifecycle(LifecycleNode):
    def __init__(self):
        super().__init__('robot_lifecycle')
        self._publisher = None
        self._timer = None
        self.get_logger().info('Node cree !')

    # ── CONFIGURE ──────────────────────────────
    def on_configure(self, state: State) -> TransitionCallbackReturn:
        self.get_logger().info('Configuration du robot...')
        self._publisher = self.create_lifecycle_publisher(
            String, 'robot_status', 10)
        self.get_logger().info('Robot configure !')
        return TransitionCallbackReturn.SUCCESS

    # ── ACTIVATE ───────────────────────────────
    def on_activate(self, state: State) -> TransitionCallbackReturn:
        self.get_logger().info('Activation du robot...')
        self._timer = self.create_timer(1.0, self.timer_callback)
        self.get_logger().info('Robot actif !')
        return super().on_activate(state)

    # ── DEACTIVATE ─────────────────────────────
    def on_deactivate(self, state: State) -> TransitionCallbackReturn:
        self.get_logger().info('Desactivation du robot...')
        if self._timer:
            self._timer.cancel()
            self._timer = None
        self.get_logger().info('Robot en pause !')
        return super().on_deactivate(state)

    # ── CLEANUP ────────────────────────────────
    def on_cleanup(self, state: State) -> TransitionCallbackReturn:
        self.get_logger().info('Nettoyage...')
        self._publisher = None
        return TransitionCallbackReturn.SUCCESS

    # ── SHUTDOWN ───────────────────────────────
    def on_shutdown(self, state: State) -> TransitionCallbackReturn:
        self.get_logger().info('Arret du robot !')
        return TransitionCallbackReturn.SUCCESS

    # ── TIMER CALLBACK ─────────────────────────
    def timer_callback(self):
        msg = String()
        msg.data = f'Robot actif — {self.get_clock().now().to_msg().sec}'
        self._publisher.publish(msg)
        self.get_logger().info(f'Publie: {msg.data}')

def main():
    rclpy.init()
    node = RobotLifecycle()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()
