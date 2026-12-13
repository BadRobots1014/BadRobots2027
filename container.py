from subsystems.example_subsystem import ExampleSubsystem


class RobotContainer:
    def __init__(self) -> None:
        self.example_subsystem = ExampleSubsystem()
