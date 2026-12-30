"""extra import"""
import time
import unittest

"""core imports"""
from classes.monitors.homeAutomationDeviceMonitor import *
from classes.tools.fileTools.logFileTools.logFileTool import LogFileTool
from tests.commons.testHelpers.testDevices import *

class DoorMonitor(HomeAutomationDeviceMonitor):
    """
        example of program: an order which is not done in time is forgotten
    """
    def on_event(self, event):
        if isinstance(event, HomeAutomationDeviceValueRequestExpired):
            self.deviceManager.cancel_request(event.targetHomeAutomationDeviceUuid, event.targetHomeAutomationDeviceValueKey)

class Test_homeAutomationDeviceMonitor_f(DevicesTests, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceMonitor

            heritage:
                DevicesTests

            test scenarios:
                1. In the background: the door does not open in time, its order is forgotten, then the lamp is unplugged and comes back
    """

    def wait_until(self, condition, timeout: float = 30):
        """
            method used for wait until a condition is true
        """
        startTime = time.monotonic()

        while condition() == False and time.monotonic() - startTime < timeout:
            time.sleep(0.02)

        return condition()

    def test_scenario_door_and_lamp(self):
        manager = self.create_domicile()
        monitor = DoorMonitor(monitorName="devices", monitorInterval=0.05, deviceAnswerLimit=0.2, logFilePath=os.path.join(self.directory, "logs", "monitor.log"), readOnly=False)
        assert monitor.set_device_manager(manager) == True
        self.addCleanup(monitor.stop)
        assert monitor.start() == True
        assert self.wait_until(lambda: monitor.monitorReachableDeviceCount == 2) == True

        # nobody opens the door: it will not open tonight, when its relay comes back
        assert manager.request_value(self.relay.uuid, "open", True) == True
        # the event is created just after the end of the request: it is waited too
        assert self.wait_until(lambda: "HomeAutomationDeviceValueRequestCancelled" in [type(event).__name__ for event in self.receivedEvents.copy()]) == True
        assert self.relay.get_waiting_values() == []

        assert manager.set_device_unreachable(self.lamp.uuid) == True
        assert self.wait_until(lambda: monitor.get_unreachable_devices() == [self.lamp]) == True
        assert manager.set_device_reachable(self.lamp.uuid) == True
        assert self.wait_until(lambda: monitor.get_unreachable_devices() == []) == True
        assert monitor.stop() == True

        text = LogFileTool.read_file(monitor.logFilePath)
        for line in ["home automation device value request expired: Door, open", "home automation device unreachable: lamp", "home automation device reachable: lamp"]:
            assert line in text, line
