"""extra import"""
import unittest

"""core imports"""
from globalValues import APPLICATION_BUS
from classes.buses.busManager import BusManager
from classes.interfaces.interface import *
from tests.commons.testHelpers.testInterfaces import *

class Test_interface_f(InterfacesTests, unittest.TestCase):
    """
        functional testing class of the Interface

            heritage:
                InterfacesTests

            test scenarios:
                a system has an interface as a parameter
                a crashed interface is opened again, the system continues
                an interface already opened by the user is found again
                the user closes the interface: it stays closed
                the events of the interface are given to the buses
    """

    def test_functional_parameter_of_a_system(self):
        class TestedSystem:
            def __init__(self, interface):
                self.graphicInterface = interface

        system = TestedSystem(self.create_interface())
        assert system.graphicInterface.enable() == True
        assert system.graphicInterface.interfaceState == "open"
        assert system.graphicInterface.disable() == True

    def test_functional_crash(self):
        interface = self.create_interface()
        assert interface.enable() == True
        self.wait_opened(interface)
        pid = interface.get_process().processPid
        ProcessTool.kill_process(pid)
        assert self.wait_for(lambda: "InterfaceRestarted" in self.get_events_names()) == True
        assert (interface.interfaceState, interface.get_process().processPid != pid) == ("open", True)

    def test_functional_already_opened(self):
        first = self.create_interface()
        assert first.enable() == True
        self.wait_opened(first)
        # another program of the same system, after its restart
        second = self.create_interface()
        assert second.enable() == True
        assert second.get_process().processPid == first.get_process().processPid
        first.get_interface_monitor().stop()
        assert second.disable() == True
        first.get_process().refresh()
        assert first.get_process().processIsRunning == False

    def test_functional_closed_by_user(self):
        interface = self.create_interface(USER_CLOSING_LAUNCHER)
        assert interface.enable() == True
        assert self.wait_for(lambda: interface.is_enabled() == False) == True
        time.sleep(0.5)
        assert (interface.interfaceState, "InterfaceRestarted" in self.get_events_names()) == ("closed", False)
        # then the system can open it again
        interface.interfaceLauncherPath = self.create_launcher(WAITING_LAUNCHER, "other")
        assert interface.enable() == True

    def test_functional_buses(self):
        busManager = BusManager.create_core_manager()
        received = []
        assert busManager.subscribe(APPLICATION_BUS, "tests", received.append, ["InterfaceEvent"]) == True
        assert busManager.start() == True
        self.addCleanup(busManager.stop)
        interface = self.create_interface()
        interface.on_event = busManager.publish
        assert interface.enable() == True
        assert self.wait_for(lambda: len(received) == 1) == True
        assert received[0].className == "InterfaceOpened"
