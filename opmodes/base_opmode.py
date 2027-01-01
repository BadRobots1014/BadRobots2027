from typing import TYPE_CHECKING

import commands2
from wpilib import PeriodicOpMode

if TYPE_CHECKING:
    from robot import BiocoreBot


class BaseOpMode(PeriodicOpMode):
    def __init__(self, robot: BiocoreBot) -> None:
        super().__init__()
        self.robot = robot
        self.robot_container = robot.container

    def end(self) -> None:
        commands2.CommandScheduler.get_instance().cancel_all()
