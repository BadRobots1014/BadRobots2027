import telemetry
import wpilib

from subsystems.example_subsystem import ExampleSubsystem


class RobotContainer:
    def __init__(self) -> None:
        self.example_subsystem = ExampleSubsystem()

        self.telemetry = telemetry.get_table()

    """
    Always runs no matter which OpMode (if any) is selected.
    """

    def robotPeriodic(self) -> None:
        match_time = wpilib.DriverStationBackend.get_match_time()
        self.telemetry.log("/Match Info/Match Time", match_time)

        wpilib.DriverStationDisplay.update_lines()
