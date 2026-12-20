import telemetry
import wpilib

from subsystems.example_subsystem import ExampleSubsystem


class RobotContainer:
    def __init__(self) -> None:
        self.example_subsystem = ExampleSubsystem()

        self.telemetry = telemetry.get_table()

    def robotPeriodic(self) -> None:
        """
        Always runs no matter which OpMode (if any) is selected.
        """
        match_time = wpilib.DriverStationBackend.get_match_time()
        self.telemetry.log("/Match Info/Match Time", match_time)

        wpilib.DriverStationDisplay.update_lines()
