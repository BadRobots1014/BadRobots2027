from wpilib import autonomous
from wpiutil import Color

from opmodes.base_opmode import BaseOpMode
from robot import BiocoreBot


@autonomous(
    name="Defult Auto",
    group="Competition",
    description="The defult Auto OpMode",
    text_color=Color.BLACK,
    background_color=Color.YELLOW,
)
class DefultAutoOpMode(BaseOpMode):
    def __init__(self, robot: BiocoreBot) -> None:
        super().__init__(robot)

    def start(self) -> None:
        pass
