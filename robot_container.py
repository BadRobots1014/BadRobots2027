import phoenix6
import telemetry
import wpilib

from drive_wrapper import DriveWrapper
from generated.tuner_constants import TunerConstants
from subsystems.example_subsystem import ExampleSubsystem


class RobotContainer:
    def __init__(self) -> None:

        self.is_real_bot = wpilib.RobotBase.is_real()

        if not self.is_real_bot:
            phoenix6.SignalLogger.stop()

        self.telemetry = telemetry.get_table()

        # Subsystem Initilization
        self.example_subsystem = ExampleSubsystem()

        self.drive_wrapper = DriveWrapper(TunerConstants.create_drivetrain())


        # Telemetry
        self.drive_wrapper.drivetrain.register_telemetry(
            self.drive_wrapper.logger.telemeterize
        )

    def robotPeriodic(self) -> None:
        """
        Always runs no matter which OpMode (if any) is selected.
        """
        match_time = wpilib.MatchState.get_match_time()
        self.telemetry.log("/Match Info/Match Time", match_time)

        wpilib.DriverStationDisplay.update_lines()
