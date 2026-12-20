from wpilib import teleop
from wpiutil import Color

from controllers.example_controller import ExampleController
from opmodes.base_opmode import BaseOpMode
from robot import BiocoreBot


@teleop(
    name="Defult TeleOp",
    group="Competition",
    description="The defult TeleOp OpMode for regular driving",
    text_color=Color.BLACK,
    background_color=Color.YELLOW,
)
class DefultTeleOpOpMode(BaseOpMode):
    def __init__(self, robot: BiocoreBot) -> None:
        super().__init__(robot)

        self.main_controller = (
            ExampleController()
        )  # TODO: Replace this with the actual drive controller

    def start(self) -> None:
        self.main_controller.configure(self.robot_container)

    def periodic(self) -> None:
        pass
