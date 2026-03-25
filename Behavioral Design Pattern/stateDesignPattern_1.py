class SignalState:
    def action(self):
        pass

class Red(SignalState):
    def action(self):
        print("STOP")


class Green(SignalState):
    def action(self):
        print("GO")


class Yellow(SignalState):
    def action(self):
        print("READY")


class TrafficSignal:
    def __init__(self):
        self.state = Red()   # default state

    def change(self, state):
        self.state = state

    def show(self):
        self.state.action()

signal = TrafficSignal()

signal.show()

signal.change(Green())
signal.show()

signal.change(Yellow())
signal.show()
