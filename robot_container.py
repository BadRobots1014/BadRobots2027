from subsystems.example_subsystem import ExampleSubsystem


class RobotContainer:
    def __init__(self) -> None:
        self.example_subsystem = ExampleSubsystem()

        self.num = 104

    """
    Always runs no matter which OpMode (if any) is selected.
    """

    def robotPeriodic(self) -> None:
        pass
