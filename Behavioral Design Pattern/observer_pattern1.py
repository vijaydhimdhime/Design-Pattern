
class Subject:
    def __init__(self):
        self.observer = []

    def attch(self, observer):
        self.observer.append(observer)

    def notify(self, data):
        for observer in self.observer:
            observer.update(data)

class Observer:
    def update(self, data):
        print(f"received update : {data}")


subject=Subject()

obs1=Observer()
obs2=Observer()
obs3=Observer()
obs4=Observer()



subject.attch(obs1)
subject.attch(obs2)
subject.attch(obs3)
subject.attch(obs4)


subject.notify("New Notification")