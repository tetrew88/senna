"""extra import"""
import unittest

"""core imports"""
from classes.interfaces.interfaceMonitor import *
from tests.commons.testHelpers.testInterfaces import *

class Test_interfaceMonitor_f(InterfacesTests, unittest.TestCase):
    """
        functional testing class of the InterfaceMonitor

            heritage:
                InterfacesTests

            test scenarios:
                after too many crashes, the spare program is opened
                without spare program, nothing is opened
    """

    def watch(self, hasSpare: bool):
        """
            method used for watch a program which always crashes
        """
        monitor = InterfaceMonitor(monitorName="tests", monitorInterval=0.1, readOnly=False)
        self.addCleanup(monitor.stop_process, SPARE_INTERFACE_PROCESS_NAME, 1, True)
        self.addCleanup(monitor.stop)

        if hasSpare:
            assert monitor.set_spare_process(SennaProcess(processCommand=[ProcessTool.get_python_path(), "-c", STUBBORN_LAUNCHER], readOnly=False)) == True

        assert monitor.add_process(INTERFACE_PROCESS_NAME, SennaProcess(processCommand=[ProcessTool.get_python_path(), "-c", CRASHING_LAUNCHER], readOnly=False)) == True
        assert monitor.start_process(INTERFACE_PROCESS_NAME) == monitor.start() == True

        return monitor

    def test_functional_spare(self):
        monitor = self.watch(True)
        assert self.wait_for(lambda: monitor.get_interface_process_name() == SPARE_INTERFACE_PROCESS_NAME and monitor.get_process_state(SPARE_INTERFACE_PROCESS_NAME) == PROCESS_RUNNING) == True

    def test_functional_without_spare(self):
        monitor = self.watch(False)
        assert self.wait_for(lambda: monitor.get_process_state(INTERFACE_PROCESS_NAME) not in (PROCESS_RUNNING, PROCESS_WAITING, PROCESS_CRASHED)) == True
        assert monitor.get_interface_process_name() == INTERFACE_PROCESS_NAME
