from wpilib import teleop

from controllers.example_controller import ExampleController
from opmodes.base_opmode import BaseOpMode
from robot import BiocoreBot


@teleop(
    name="Defult TeleOp",
    group="Competition",
    description="The defult TeleOp OpMode for regular driving",
)
class DefultTeleOpOpMode(BaseOpMode):
    def __init__(self, robot: BiocoreBot) -> None:
        super().__init__(robot)

        self.main_controller = (
            ExampleController()
        )  # TODO: Replace this with the actual drive controller
        pass

    def start(self) -> None:
        self.main_controller.configure(self.robot_container)
        pass

    def periodic(self) -> None:
        print(self.robot_container.num)
