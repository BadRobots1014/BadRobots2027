from controller_wrapper import ControllerWrapper
from robot_container import RobotContainer


class MainController(ControllerWrapper):
    def __init__(self):
        super().__init__(self.DRIVER_PORT)

    def configure(self, robot: RobotContainer) -> None:

        # Note that X is defined as forward according to WPILib convention,
        # and Y is defined as to the left according to WPILib convention.
        robot.drive_wrapper.drivetrain.set_default_command(
            robot.drive_wrapper.field_centric_drive_command(
                lambda: self.getLeftY() * robot.drive_wrapper.max_speed,
                lambda: self.getLeftX() * robot.drive_wrapper.max_speed,
                lambda: self.getRightX() * robot.drive_wrapper.max_angular_speed,
            )
        )
