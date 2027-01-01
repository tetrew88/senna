"""extra import"""
import unittest

"""core imports"""
from classes.buses.bus import *
from classes.users.admin import Admin
from classes.users.user import User
from tests.commons.testHelpers.testBuses import *

class Test_bus_f(BusTests, unittest.TestCase):
    """
        functional testing class of the Bus

            heritage:
                BusTests

            test scenarios:
                bus of users
                slow subscriber
                subscriber which publishes
                subscriber which stops the bus
                subscriber which leaves
                many publishers
    """

    def test_scenario_bus_of_users(self):
        welcomed = []
        bus = Bus(busName="users", busClassesNames=["User"], readOnly=False)
        bus.subscribe("welcome", lambda user: welcomed.append(user.userName))
        self.start_bus(bus)
        # the daughters of User are carried too
        assert bus.publish(User(userName="tetrew")) == bus.publish(Admin(userName="admin")) == True
        assert bus.publish(MainClass()) == False
        assert bus.stop() == True
        assert welcomed == ["tetrew", "admin"]

    def test_scenario_slow_subscriber(self):
        handler, entered, release, received = self.create_blocked_handler()
        fast = []
        bus = self.start_bus(Bus(readOnly=False))
        bus.subscribe("slow", handler)
        bus.subscribe("fast", fast.append)

        for index in range(50):
            bus.publish(MainClass(id=index))

        # the slow one is still at its first element, the other one has finished
        assert self.wait_until(lambda: len(fast) == 50) == True
        assert len(received) <= 1
        release.set()
        assert bus.stop() == True
        assert [element.id for element in received] == [element.id for element in fast] == list(range(50))

    def test_scenario_subscriber_which_publishes(self):
        received = []
        bus = self.start_bus(Bus(readOnly=False))
        bus.subscribe("double", lambda element: element.id < 8 and bus.publish(MainClass(id=element.id * 2)))
        bus.subscribe("all", lambda element: received.append(element.id))
        bus.publish(MainClass(id=1))
        assert self.wait_until(lambda: received == [1, 2, 4, 8]) == True

    def test_scenario_subscriber_which_stops_the_bus(self):
        answers = []
        bus = self.start_bus(Bus(readOnly=False))
        bus.subscribe("end", lambda element: answers.append(bus.stop()))
        bus.subscribe("other", str)
        bus.publish(MainClass())
        assert self.wait_until(lambda: bus.busIsRunning == False) == True
        assert answers == [True]
        assert bus.start() == True

    def test_scenario_subscriber_which_leaves(self):
        received = []
        bus = self.start_bus(Bus(readOnly=False))

        def only_once(element):
            received.append(element)
            bus.unsubscribe("once")

        bus.subscribe("once", only_once)
        bus.publish(MainClass())
        assert self.wait_until(lambda: bus.busSubscribersCount == 0) == True
        bus.publish(MainClass())
        bus.stop()
        assert len(received) == 1

    def test_scenario_many_publishers(self):
        received = []
        bus = self.start_bus(Bus(readOnly=False))
        bus.subscribe("all", received.append)
        threads = [threading.Thread(target=lambda: [bus.publish(MainClass()) for index in range(100)]) for number in range(5)]

        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join()

        assert bus.stop() == True
        assert len(received) == bus.busElementsCount == 500
