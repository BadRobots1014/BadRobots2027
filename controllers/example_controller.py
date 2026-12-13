from commands.example_command import ExampleCommand
from container import RobotContainer
from controller import ControllerWrapper


class ExampleController(ControllerWrapper):
    def __init__(self) -> None:
        super().__init__(self.DRIVER_PORT)

    def configure(self, robot: RobotContainer) -> None:
        self.controller.button(1).on_true(ExampleCommand(robot.example_subsystem))
