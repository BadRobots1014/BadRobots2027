from commands2 import Command, Subsystem


class ExampleSubsystem(Subsystem):
    def __init__(self) -> None:
        # This code runs when the subsystem is originally constructed
        super().__init__()

    def periodic(self) -> None:
        # This code runs every period of the robot (roughly 20ms)
        pass

    def set_default_command(self, command: Command) -> None:
        # This code runs every period of the robot until it is interrupted by a command requiring this subsystem
        pass
