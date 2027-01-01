from wpilib import teleop
from wpiutil import Color

from controllers.example_controller import ExampleController
from opmodes.base_opmode import BaseOpMode
from robot import BiocoreBot


@teleop(
    name="Example TeleOp",
    group="Test",
    description="Code Example TeleOp",
    text_color=Color.LIGHT_GRAY,
    background_color=Color.DARK_GRAY,
)
class ExampleOpMode(BaseOpMode):
    def __init__(self, robot: BiocoreBot) -> None:
        super().__init__(robot)
        # This code runs when the OpMode is first constructed
        self.example_controller = ExampleController()
        pass

    def disabled_periodic(self) -> None:
        # This code runs when the OpMode is selected but not enabled
        pass

    def periodic(self) -> None:
        # This code runs when the OpMode is selected and enabled
        pass

    def start(self) -> None:
        # This code runs when the OpMode transitions from disabled to enabled
        self.example_controller.configure(self.robot_container)
        pass

    def end(self) -> None:
        # This code runs when the OpMode transitions from enabled to disabled
        pass
