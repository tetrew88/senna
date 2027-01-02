"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.interfaces.interfaceMonitor import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testInterfaces import *

class Test_interfaceMonitor_u(InterfacesTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the InterfaceMonitor

            heritage:
                InterfacesTests
                CommonClassTests_u

            test list (in addition to the inherited tests):
                creation
                spare process
                watched program
                events
    """

    coreClass = InterfaceMonitor

    def setUp(self):
        InterfacesTests.setUp(self)
        self.instance = InterfaceMonitor(monitorName="tests", readOnly=False)
        self.addCleanup(self.instance.stop)

    def test_creation(self):
        assert (self.instance.isConform, self.instance.monitorInterval, self.instance.get_interface_process_name()) == (True, INTERFACE_MONITOR_INTERVAL, None)
        with self.assertRaises(TypeError):
            InterfaceMonitor(monitorName=1)

    def test_spare_process(self):
        process = Process(processCommand=[ProcessTool.get_python_path(), "-c", "pass"], readOnly=False)
        assert self.instance.set_spare_process(process) == self.instance.set_spare_process(None) == True
        assert self.instance.set_spare_process("bad") == False

    def test_watched_program(self):
        for name in [INTERFACE_PROCESS_NAME, SPARE_INTERFACE_PROCESS_NAME]:
            assert self.instance.add_process(name, Process(processCommand=[ProcessTool.get_python_path(), "-c", "pass"], readOnly=False)) == True
            # the spare one takes the place of the other
            assert self.instance.get_interface_process_name() == name
        self.instance.forget_processes()
        self.instance.forget_processes()
        assert self.instance.get_process_names() == []

    def test_events(self):
        received = []
        interface = mock.Mock()
        interface.receive_process_event = lambda event, name: received.append(type(event).__name__)
        # without interface, nothing happens
        self.instance.on_event(ProcessRestartLimitReached())
        self.instance.set_interface(interface)
        self.instance.on_event(ProcessRestartLimitReached())
        self.instance.on_event(ProcessEvent())
        # the events of the monitor itself are not about the program
        self.instance.on_event(Event())
        assert received == ["ProcessRestartLimitReached", "ProcessEvent"]
