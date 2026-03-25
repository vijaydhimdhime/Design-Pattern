# Command Interface
class Command:
    def execute(self):
        pass


# Receiver
class Light:
    def on(self):
        print("Light ON")

    def off(self):
        print("Light OFF")


# Concrete Commands
class LightOnCommand(Command):
    def __init__(self, light):
        self.light = light

    def execute(self):
        self.light.on()


class LightOffCommand(Command):
    def __init__(self, light):
        self.light = light

    def execute(self):
        self.light.off()


# Invoker
class RemoteControl:
    def set_command(self, command):
        self.command = command

    def press_button(self):
        self.command.execute()


light = Light()

on_cmd = LightOnCommand(light)
off_cmd = LightOffCommand(light)

remote = RemoteControl()

remote.set_command(on_cmd)
remote.press_button()   # Light ON

remote.set_command(off_cmd)
remote.press_button()   # Light OFF