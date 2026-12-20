import commands2
from wpilib import OpModeRobot

from robot_container import RobotContainer

# DO NOT TOUCH THIS FILE UNLESS YOU HAVE GOOD REASON TO DO SO


class BiocoreBot(OpModeRobot):
    def __init__(self, *, auto_discover: bool = True):
        super().__init__(auto_discover=auto_discover)

        self.container = RobotContainer()

    def robot_periodic(self) -> None:
        commands2.CommandScheduler.get_instance().run()
        self.container.robotPeriodic()

    def none_periodic(self) -> None:
        pass

    def driver_station_connected(self) -> None:
        pass

    
