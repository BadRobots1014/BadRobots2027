from commands2 import Command

from subsystems.example_subsystem import ExampleSubsystem


class ExampleCommand(Command):
    def __init__(self, subsystem: ExampleSubsystem) -> None:
        super().__init__()
        # This code runs when the command is first constructed
        self.example_subsystem = subsystem
        self.add_requirements(subsystem)
        pass

    def initialize(self) -> None:
        # This code runs when the command is initially added to the scheduler
        pass

    def execute(self) -> None:
        # This code runs every period of the robot (roughly 20ms)
        pass

    def isFinished(self) -> bool:
        # This code runs every period of the robot after execute to determine whether it needs to end
        pass

    def end(self, interrupted: bool) -> None:
        # This code runs when the command is canceled or interrupted
        pass
