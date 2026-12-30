"""extra import"""
import threading
import time
import unittest

"""core imports"""
from classes.events.errors.error import Error
from classes.monitors.homeAutomationDeviceMonitor import *
from tests.commons.testHelpers.testDevices import *

class Test_homeAutomationDeviceMonitor_s(DevicesTests, unittest.TestCase):
    """
        security testing class of the HomeAutomationDeviceMonitor

            heritage:
                DevicesTests

            test scenarios:
                1. The monitor never changes a device
                2. An address and a secret content are never in the log, the events or the monitor
                3. Devices used by several threads during the checks
    """

    def setUp(self):
        DevicesTests.setUp(self)
        self.events = []
        self.manager = self.create_domicile()
        self.monitor = HomeAutomationDeviceMonitor(monitorInterval=0.01, deviceAnswerLimit=0.01, deviceSilenceLimit=0.01, logFilePath=os.path.join(self.directory, "monitor.log"), readOnly=False)
        self.monitor.on_event = self.events.append
        assert self.monitor.set_device_manager(self.manager) == True
        self.addCleanup(self.monitor.stop)

    def test_security_monitor_only_reads(self):
        assert self.manager.request_value(self.relay.uuid, "open", True) == True
        data = [device.to_dict() for device in self.manager.get_devices()]
        self.monitor.check()
        time.sleep(0.05)
        self.monitor.check()
        assert len(self.events) == 3
        assert [device.to_dict() for device in self.manager.get_devices()] == data

    def test_security_private_informations(self):
        assert self.manager.request_value(self.relay.uuid, "code", RELAY_CODE) == True
        self.monitor.check()
        time.sleep(0.05)
        self.monitor.check()
        assert HomeAutomationDeviceValueRequestExpired in [type(event) for event in self.events]

        with open(self.monitor.logFilePath, encoding=BYTES_ENCODING) as logFile:
            exported = [logFile.read(), str(self.monitor), self.monitor.to_json(), *[event.to_json() for event in self.events], *[str(event) for event in self.events]]
        for text in exported:
            for secret in (RELAY_CODE, RELAY_ADDRESS, LAMP_ADDRESS):
                assert secret not in text, secret

    def test_security_several_threads(self):
        errors = []
        self.monitor.deviceAnswerLimit = self.monitor.deviceSilenceLimit = 60

        def use_devices(number: int):
            try:
                for content in range(10):
                    assert self.manager.request_value(self.lamp.uuid, "brightness", content) == True
                    assert self.manager.confirm_value(self.lamp.uuid, "brightness", content) == True
                    device = HomeAutomationDevice(homeAutomationDeviceName=f"device {number}", readOnly=False)
                    assert self.manager.add_device(device) == True
                    assert self.manager.remove_device(device.uuid) == True
            except Exception as error:
                errors.append(error)

        assert self.monitor.start() == True
        threads = [threading.Thread(target=use_devices, args=(number,), daemon=True) for number in range(3)]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join(60)

        assert [thread for thread in threads if thread.is_alive()] == []
        assert errors == []
        assert self.monitor.stop() == True
        assert self.monitor.check() == True
        assert self.monitor.monitorDeviceCount == 2
        assert [event for event in self.events if isinstance(event, Error)] == []
