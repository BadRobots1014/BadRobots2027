import commands2
from wpilib import PeriodicOpMode, teleop

from container import RobotContainer
from controllers.example_controller import ExampleController


@teleop(name="Example TeleOp", group="Test OpModes", description="Code Example TeleOp")
class ExampleOpMode(PeriodicOpMode):
    def __init__(self) -> None:
        super().__init__()
        # This code runs when the OpMode is first constructed
        self.robot = RobotContainer()
        self.example_controller = ExampleController()
        pass

    def disabled_periodic(self) -> None:
        # This code runs when the OpMode is selected but not enabled
        pass

    def start(self) -> None:
        # This code runs when the OpMode transitions from disabled to enabled
        self.example_controller.configure(self.robot)
        pass

    def periodic(self) -> None:
        # This code runs every period of the robot (roughly 20ms)
        commands2.CommandScheduler.get_instance().run()
        pass

    def end(self) -> None:
        # This code runs when the OpMode transitions from enabled to disabled
        commands2.CommandScheduler.get_instance().cancel_all()
        pass
