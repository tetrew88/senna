"""extra import"""
import unittest

"""core imports"""
from classes.buses.busManager import *
import subprocess
import sys
from globalValues import NETWORK_BUS_REFUSED_CLASSES
from classes.events.busEvents.busOperationEvents.busStarted import BusStarted
from classes.events.errors.monitorErrors.monitorOperationErrors.failedStartMonitor import FailedStartMonitor
from classes.events.processEvents.processOperationEvents.processCrashed import ProcessCrashed
from classes.events.userEvents.userOperationEvents.userLoggedIn import UserLoggedIn
from classes.registries.classRegistry import ClassRegistry
from tests.commons.testHelpers.testBuses import *

class Test_busManager_f(BusTests, unittest.TestCase):
    """
        functional testing class of the BusManager

            heritage:
                BusTests

            test scenarios:
                events on the good buses
                classes of the core buses
                bus of a mod
                core without home automation
    """

    def test_scenario_events_on_the_good_buses(self):
        manager = BusManager.create_core_manager()
        self.addCleanup(self.end_bus, manager)
        received = {name: [] for name in manager.busesNames}

        for name in manager.busesNames:
            assert manager.subscribe(name, "all", received[name].append) == True

        assert manager.start() == True
        assert manager.publish(UserLoggedIn()) == ["events", "users"]
        assert manager.publish(ProcessCrashed()) == ["events", "system"]
        assert manager.publish(FailedStartMonitor()) == ["errors", "events"]
        assert manager.publish(BusStarted()) == []
        assert manager.stop() == True
        assert {name: len(events) for name, events in received.items() if events != []} == {"errors": 1, "events": 3, "system": 1, "users": 1}

    def test_scenario_classes_of_the_core_buses(self):
        # a class renamed in the core must be renamed in CORE_BUSES_CLASSES too
        registry = ClassRegistry()
        for classesNames in [*CORE_BUSES_CLASSES.values(), NETWORK_BUS_REFUSED_CLASSES]:
            for name in classesNames:
                assert registry.have_class(name) == True, name

    def test_scenario_bus_of_a_mod(self):
        class MusicBus(EventBus):
            def is_element_accepted(self, element):
                return EventBus.is_element_accepted(self, element) and "music" in element.tags

        played = []
        manager = BusManager.create_core_manager()
        self.addCleanup(self.end_bus, manager)
        manager.add_bus(MusicBus(busName="music", readOnly=False))
        manager.subscribe("music", "player", played.append)
        manager.start()
        assert manager.publish(Event(tags=["music"])) == ["events", "music"]
        assert manager.publish(Event()) == ["events"]
        manager.stop()
        assert len(played) == 1

    def test_scenario_core_without_home_automation(self):
        code = "import sys, classes.buses.busManager; print([name for name in sys.modules if name.startswith('classes.homeAutomation')])"
        result = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True)
        assert result.stdout.strip() == "[]", result.stderr
