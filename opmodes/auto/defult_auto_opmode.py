from wpilib import autonomous

from opmodes.base_opmode import BaseOpMode
from robot import BiocoreBot


@autonomous(
    name="Defult Auto",
    group="Competition",
    description="The defult Auto OpMode",
)
class DefultAutoOpMode(BaseOpMode):
    def __init__(self, robot: BiocoreBot) -> None:
        super().__init__(robot)

    def start(self) -> None:
        pass
