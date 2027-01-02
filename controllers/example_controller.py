from commands.example_command import ExampleCommand
from controller_wrapper import ControllerWrapper
from robot_container import RobotContainer


class ExampleController(ControllerWrapper):
    def __init__(self) -> None:
        super().__init__(self.DRIVER_PORT)

    def configure(self, robot: RobotContainer) -> None:
        self.controller.button(1).on_true(ExampleCommand(robot.example_subsystem))
